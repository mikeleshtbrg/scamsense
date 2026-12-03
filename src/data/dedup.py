"""
Filter 4 - near-duplicate removal (ScamSense data filtering chain).

Embeds every chat with SBERT, and inside each class removes chats whose
cosine similarity to an already-kept chat is above the threshold.

Run from the repo root:
    python src/data/dedup.py --input data/processed/filtered_f3.jsonl
"""
import argparse
import hashlib
import json
import os
import random

import numpy as np
import pandas as pd

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def chat_to_text(chat):
    """Turn one chat record into a single string: 'speaker: text' per line."""
    lines = []
    for m in chat.get("messages", []):
        if isinstance(m, dict):
            speaker = m.get("speaker") or m.get("sender") or m.get("role") or m.get("user") or ""
            text = m.get("text") or m.get("content") or m.get("message") or ""
            lines.append(f"{speaker}: {text}".strip(": "))
        else:
            lines.append(str(m))
    return "\n".join(lines)


def load_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def embed(texts, max_len):
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer(MODEL_NAME)
    model.max_seq_length = max_len
    tok = model.tokenizer
    n_trunc = sum(len(tok(t)["input_ids"]) > max_len for t in texts)
    emb = model.encode(texts, batch_size=64, show_progress_bar=True,
                       normalize_embeddings=True, convert_to_numpy=True)
    return emb, n_trunc


def dedup_class(idx, emb, thr):
    """Greedy: walk chats in file order; keep a chat, then drop every later
    chat in the same class whose cosine to it is > thr."""
    sub = emb[idx]
    sim = sub @ sub.T                      # cosine, because vectors are normalized
    np.fill_diagonal(sim, -1.0)
    dropped = np.zeros(len(idx), dtype=bool)
    pairs = []
    for i in range(len(idx)):
        if dropped[i]:
            continue
        for j in np.where(sim[i, i + 1:] > thr)[0] + i + 1:
            if not dropped[j]:
                dropped[j] = True
                pairs.append((idx[i], idx[j], float(sim[i, j])))
    max_sim = sim.max(axis=1) if len(idx) > 1 else np.zeros(len(idx))
    return dropped, pairs, max_sim


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--output", default="data/processed/filtered_f4_dedup.jsonl")
    ap.add_argument("--threshold", type=float, default=0.9)
    ap.add_argument("--max_len", type=int, default=512)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--emb_cache", default="data/processed/sbert_embeddings.npy")
    ap.add_argument("--report_dir", default="results/metrics")
    ap.add_argument("--plot", default="visuals/dedup_maxsim_hist.png")
    args = ap.parse_args()

    R = args.report_dir
    os.makedirs(R, exist_ok=True)
    os.makedirs(os.path.dirname(args.plot) or ".", exist_ok=True)
    os.makedirs(os.path.dirname(args.output), exist_ok=True)

    chats = load_jsonl(args.input)
    texts = [chat_to_text(c) for c in chats]
    # label can be top-level ("label") or inside the config ("config": {"label": ...})
    labels = [c.get("label") or (c.get("config") or {}).get("label") or "UNKNOWN" for c in chats]
    print(f"Loaded {len(chats)} chats from {args.input}")
    print("Example text of chat 0:\n" + texts[0][:400] + "\n...")

    # 1) embeddings, cached so a second run is instant.
    # The cache key is a hash of the texts + model + max_len, so a different
    # input file (even with the same number of chats) never reuses old embeddings.
    key = hashlib.sha256(
        (MODEL_NAME + str(args.max_len) + "\x00".join(texts)).encode("utf-8")).hexdigest()[:16]
    base, ext = os.path.splitext(args.emb_cache)
    cache_path = f"{base}_{key}{ext or '.npy'}"
    if os.path.exists(cache_path):
        emb, n_trunc = np.load(cache_path), -1
        print(f"Loaded cached embeddings from {cache_path}")
    else:
        emb, n_trunc = embed(texts, args.max_len)
        os.makedirs(os.path.dirname(cache_path) or ".", exist_ok=True)
        np.save(cache_path, emb)

    # 2) dedup inside each class
    labels_arr = np.array(labels)
    keep = np.ones(len(chats), dtype=bool)
    all_pairs, rows, max_sim_all = [], [], np.zeros(len(chats))
    for lab in sorted(set(labels)):
        idx = np.where(labels_arr == lab)[0]
        dropped, pairs, max_sim = dedup_class(idx, emb, args.threshold)
        keep[idx[dropped]] = False
        max_sim_all[idx] = max_sim
        all_pairs += [(lab, a, b, s) for a, b, s in pairs]
        rows.append({"label": lab, "before": len(idx), "removed": int(dropped.sum()),
                     "after": int(len(idx) - dropped.sum()),
                     "removed_pct": round(100 * dropped.mean(), 2)})

    # 3) cross-class near-duplicates: NOT removed here, only flagged (label noise?)
    sim = emb @ emb.T
    np.fill_diagonal(sim, -1.0)
    ii, jj = np.where(np.triu(sim > args.threshold, k=1))
    cross = [(labels[a], labels[b], int(a), int(b), float(sim[a, b]))
             for a, b in zip(ii, jj) if labels[a] != labels[b]]

    # 4) save kept chats
    with open(args.output, "w", encoding="utf-8") as f:
        for c, k in zip(chats, keep):
            if k:
                f.write(json.dumps(c, ensure_ascii=False) + "\n")

    # 5) pairs table
    pairs_df = pd.DataFrame(all_pairs, columns=["label", "kept_idx", "removed_idx", "cosine"])
    ids = [c.get("config_id") for c in chats]  # config ids, so the filter funnel can count removals per config
    pairs_df.insert(2, "kept_id", [ids[i] for i in pairs_df.kept_idx])
    pairs_df.insert(4, "removed_id", [ids[i] for i in pairs_df.removed_idx])
    pairs_df["kept_text"] = [texts[i] for i in pairs_df.kept_idx]
    pairs_df["removed_text"] = [texts[i] for i in pairs_df.removed_idx]
    pairs_df.to_csv(f"{R}/dedup_pairs.csv", index=False)
    pd.DataFrame(cross, columns=["label_a", "label_b", "idx_a", "idx_b", "cosine"]) \
        .to_csv(f"{R}/dedup_cross_class.csv", index=False)

    # 6) histogram of each chat's nearest neighbour in its class
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.figure(figsize=(7, 4))
    plt.hist(max_sim_all, bins=50, color="#4C78A8")
    plt.axvline(args.threshold, color="#E45756", linestyle="--", label=f"threshold {args.threshold}")
    plt.xlabel("cosine to nearest chat in the same class")
    plt.ylabel("number of chats")
    plt.title("SBERT near-duplicate check (filter 4)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(args.plot, dpi=150)

    # 7) 10 pairs for manual review: 5 borderline (closest to the threshold), 5 random
    rng = random.Random(args.seed)
    review = pairs_df.sort_values("cosine").head(5)
    rest = pairs_df.drop(review.index)
    if len(rest):
        review = pd.concat([review, rest.loc[rng.sample(list(rest.index), min(5, len(rest)))]])
    below = []  # 3 pairs just under the threshold, to see what we KEEP
    for lab in sorted(set(labels)):
        idx = np.where(labels_arr == lab)[0]
        s = emb[idx] @ emb[idx].T
        a, b = np.where(np.triu((s > args.threshold - 0.05) & (s <= args.threshold), k=1))
        below += [(lab, idx[x], idx[y], float(s[x, y])) for x, y in zip(a, b)]
    below = rng.sample(below, min(3, len(below)))

    with open(f"{R}/dedup_manual_review.md", "w", encoding="utf-8") as f:
        f.write("# Filter 4 - manual review of removed pairs\n\n")
        f.write("For each pair write: near-identical? (yes/no) and a short note.\n\n")
        for n, r in enumerate(review.itertuples(), 1):
            f.write(f"## Pair {n} | class: {r.label} | cosine: {r.cosine:.3f}\n\n")
            f.write(f"### KEPT (row {r.kept_idx}, {r.kept_id})\n```\n{r.kept_text}\n```\n\n")
            f.write(f"### REMOVED (row {r.removed_idx}, {r.removed_id})\n```\n{r.removed_text}\n```\n\n")
            f.write("- Near-identical? **___**\n- Note: ___\n\n---\n\n")
        f.write("# Bonus: pairs just BELOW the threshold (kept both)\n\n")
        for n, (lab, a, b, s) in enumerate(below, 1):
            f.write(f"## Below-pair {n} | class: {lab} | cosine: {s:.3f}\n\n")
            f.write(f"```\n{texts[a]}\n```\n\n```\n{texts[b]}\n```\n\n- Should these be duplicates? **___**\n\n---\n\n")

    # 8) report
    table = pd.DataFrame(rows)
    total = {"label": "TOTAL", "before": table.before.sum(), "removed": table.removed.sum(),
             "after": table.after.sum(),
             "removed_pct": round(100 * table.removed.sum() / table.before.sum(), 2)}
    table = pd.concat([table, pd.DataFrame([total])], ignore_index=True)
    after_dist = (table[table.label != "TOTAL"].set_index("label").after / total["after"] * 100).round(1)
    with open(f"{R}/dedup_report.md", "w", encoding="utf-8") as f:
        f.write("# Filter 4 - SBERT dedup report\n\n")
        f.write(f"- Input: `{args.input}` ({len(chats)} chats)\n")
        f.write(f"- Model: `{MODEL_NAME}`, max_seq_length={args.max_len}, normalized embeddings\n")
        f.write(f"- Rule: inside each class, remove a chat if cosine > {args.threshold} to a kept chat\n")
        if n_trunc >= 0:
            f.write(f"- Chats longer than {args.max_len} tokens (truncated for embedding): "
                    f"{n_trunc} ({100 * n_trunc / len(chats):.1f}%)\n")
        f.write(f"- Output: `{args.output}` ({int(keep.sum())} chats)\n\n")
        f.write("## Per class\n\n" + table.to_markdown(index=False) + "\n\n")
        f.write("## Class share after dedup (%)\n\n" + after_dist.to_frame("pct").to_markdown() + "\n\n")
        f.write(f"## Cross-class pairs above {args.threshold} (not removed, check by hand)\n\n")
        f.write(f"{len(cross)} pairs, see `{R}/dedup_cross_class.csv`\n\n")
        f.write("## Nearest-neighbour cosine (same class)\n\n")
        f.write(pd.Series(max_sim_all).describe().round(3).to_frame("cosine").to_markdown() + "\n\n")
        f.write(f"Histogram: `{args.plot}`\n\n")
        f.write("## Manual check of 10 removed pairs\n\nSee `dedup_manual_review.md`. Result: __/10 near-identical.\n")

    print(table.to_string(index=False))
    print(f"Cross-class pairs > {args.threshold}: {len(cross)}")
    print(f"Wrote: {args.output}, {R}/dedup_report.md, {R}/dedup_pairs.csv, "
          f"{R}/dedup_manual_review.md, {args.plot}")


if __name__ == "__main__":
    main()
