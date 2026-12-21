# Robustness: synthetic -> real gap, input noise, subgroups (2026-12-21)

How the numbers are read was fixed before the runs: `robustness_plan.md` (with an addendum for the chat-only DeBERTa).
Tables: `robustness_main.md` (one row per model), `robustness_perturb.md` (every model x set x perturbation),
`robustness_subgroups.md` (generator, length band, "scam" in the chat, platform). Every number comes from
`python -m src.evaluation.robustness table`; candidates for the examples from `... robustness examples`.

Real test set = the dev set: 21 real scam chats (phishing 9, impersonation 10, fake_middleman 2; no fake_payment)
and 18 legit chats written with other LLMs (synthetic_other). **False alarms on real legit chats are not measured
here**: the dev set has none. The 6 real legit chats and the 21 newer real chats enter only in the final run.
F1 between types on real is a macro-F1 over 3 classes, one of them with 2 chats: a single chat moves it by 0.05 to 0.3,
so on real we read the counts (warned, right type).

## 1. Synthetic -> real gap

| model | val (GPT-5-mini) | val, no `[EVENT]` | xgen_val (4 other LLMs) | real: F1 between types | real: warned | real: right type | FA xgen_val legit | FA synthetic_other |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| TF-IDF + LR | 0.991 | 0.985 | 0.718 | 0.407 | 13/21 | 11/21 | 23/55 | 8/18 |
| SBERT + LR | 0.928 | 0.894 | 0.507 | 0.505 | 19/21 | 12/21 | 47/55 | 13/18 |
| DeBERTa chat + events | 0.999 ± 0.001 | 0.995 ± 0.007 | 0.809 ± 0.004 | 0.440 ± 0.042 | 14.3/21 | 11.0/21 | 3.7/55 | 3.0/18 |
| **DeBERTa chat only (chosen)** | 0.996 ± 0.003 | (same) | 0.824 ± 0.017 | 0.553 ± 0.052 | 17.0/21 | 14.3/21 | 8.7/55 | 3.7/18 |
| Llama-3.1-8B zero-shot | 0.502 | 0.528 | 0.732 | 0.446 | 15/21 | 11/21 | 2/55 | 1/18 |
| Llama-3.1-8B few-shot (2 per class) | 0.819 * | — | 0.804 | 0.698 | 20/21 | 14/21 | 36/55 | 8/18 |

DeBERTa: mean ± sd over 3 seeds. * val of batch 1 only (231 chats). Few-shot flags 60% of val legit chats.

- **Fine-tuned models lose most of their score outside the generator they were trained on.** From val without
  `[EVENT]` to real: TF-IDF -0.58, DeBERTa chat + events -0.55, DeBERTa chat only -0.44, SBERT -0.39 (SBERT keeps its
  real score only by alarming on most legit chats: 47/55 and 13/18). Llama zero-shot: -0.08 (from 0.528), or -0.06
  from the val with events.
- **Which earlier result do we look like?** Topcuoglu et al. (2026): fine-tuned BERT 0.59 -> 0.393 micro-F1 on a new
  distribution, zero-shot LLM about level (0.596). Our rule: the result matches theirs if DeBERTa's drop is at least
  0.10 larger than Llama zero-shot's. It is (0.44 vs 0.08), so the **direction** matches Topcuoglu: the fine-tuned
  encoder is the unstable one, the zero-shot LLM is stable. The **ranking** does not match: on both new distributions
  the chosen DeBERTa is still above Llama zero-shot (xgen_val 0.824 vs 0.732; real warned 17.0 vs 15, right type
  14.3 vs 11), at the cost of more false alarms (8.7/55 vs 2/55 on xgen_val legit, 3.7/18 vs 1/18). In Topcuoglu the
  LLM ended up higher. Llama zero-shot is stable because it is equally mediocre everywhere (0.50 on our own val).
- **Words drift more than meaning.** The bag-of-words model has the largest gap (0.991 -> 0.407) and the sentence
  encoder the smallest one, as the embedding analysis predicted (real chats are close to the synthetic ones in SBERT
  space, an island in TF-IDF space).
- **Generators.** xgen_val is the middle step for every fine-tuned model (DeBERTa 0.82, TF-IDF 0.72), so part of the
  gap is "another writer", part is "real chats". By generator, DeBERTa is lowest on DeepSeek (0.786) and highest on
  Gemma (0.874); Llama zero-shot is also lowest on DeepSeek (0.657).

## 2. `[EVENT]` lines and `[image]`

Real chats have no `[EVENT]` lines; 87% of val chats have one. `[image]` is not a difference (41% of val chats,
46% of xgen_val, 36% of real).

- Removing the `[EVENT]` lines from val at test time changes F1 by at most 0.034 (SBERT) and 0.005 (DeBERTa chat +
  events): no model leans on the events for its val score (rule: > 0.05). They do help the word models keep legit chats
  quiet: false alarms rise from 45 to 59 of 259 (TF-IDF) and from 120 to 156 (SBERT).
- So the val -> real gap is **not** the events at test time (0.559 vs 0.554 for DeBERTa chat + events). What changed
  real was training without them: the chat-only DeBERTa gains +0.11 on real (0.440 -> 0.553) and +2.7 warned chats.

## 3. Typos, chat slang and the word "scam"

`typo20` = about 12-14% of the words get one keyboard typo; `slang` = 6-13% of the words in their chat form.

| | val | xgen_val | real (warned) |
|---|---|---|---|
| DeBERTa chat only, typo20 | -0.007 (FA 4.0 -> 8.0/259) | **-0.059** | 17.0 -> 16.7 |
| DeBERTa chat only, slang | -0.015 (FA 4.0 -> 16.0/259) | -0.002 | 17.0 -> 17.3 |
| DeBERTa chat + events, typo20 | -0.001 | **-0.060** | 14.3 -> 15.0 |
| TF-IDF, typo20 / slang | -0.005 / -0.010 (**FA 45 -> 73**) | **-0.057** / +0.022 | 13 -> 13 / 15 |
| SBERT, typo20 / slang | -0.042 / **-0.055 (FA 120 -> 190)** | **-0.077** / +0.024 | 19 -> 20 / 21 |
| Llama zero-shot, typo20 / slang | not run | +0.017 (**FA 2 -> 7/55**) / +0.038 | 15 -> 15 / **12** |

Bold = "hurts" by the rule written before the runs.

- **Typos cost every fine-tuned model about 0.06 on xgen_val** (DeBERTa, TF-IDF, SBERT alike), and almost nothing on
  val or real. Real chats are already written with typos and short forms, so the noise there changes little; on the
  clean text of other LLMs it removes the few words the models rely on (example 2).
- **Slang makes the word models alarm on legit chats** (TF-IDF +28, SBERT +70 val legit chats). DeBERTa chat only goes
  from 4 to 16 of 259 (1.5% -> 6.2%, just under the 5-point rule). Slang lowers Llama zero-shot on real (15 -> 12 warned).
- **No model relies on the word "scam".** Removing every word that starts with "scam" leaves the warned count of both
  DeBERTa models, TF-IDF and SBERT unchanged (the chat-only DeBERTa changes no majority label at all); Llama loses 1
  (rule: 2 of the 7 real scams that contain the word).

## 4. Subgroups (original input)

- **Generator version of the val chat** (v8 batch 1 / v9 30-60-10 / v9 45-40-15): DeBERTa 0.98-1.00 on all three;
  the keyword rules fall from 0.757 (v8) to about 0.6 (v9), as expected from v9's fewer template phrases.
- **Length.** Short real scams (1-5 messages, 8 chats): the chat-only DeBERTa warns on 7.3/8 (6.3 right type), the
  events model on 5.3/8 (3.7). Long real chats (21+, 4 chats) are hard for every model: right type 1.0/4 for DeBERTa,
  0/4 for Llama zero-shot. On xgen_val, DeBERTa is weaker on 1-5 message chats (0.717) than on 6-20 (0.882), Llama
  zero-shot the other way round (0.762 vs 0.699).
- **Platform.** The chosen DeBERTa gets the right type on 9.7/12 Steam chats but 4.7/9 Discord chats (it warns on 7.3/9).

## 5. Two examples

**Example 1: one typo in a two-message real phishing chat** (test_31, phishing). The chat-only DeBERTa says phishing
(2 of 3 seeds); with one doubled letter in the password it says legit (2 of 3 seeds):

```
<USER_1>: [image] <LINK> you can download here File Password: ARENAWARS      -> phishing
<USER_1>: [image] <LINK> you can download here File Password: ARENAWWARS     -> legit
<USER_WARN>: [image]
```

A real two-message scam gives the model almost nothing to read, and a change to one made-up word decides the label.
Short real chats are where the dev set is most fragile, even though the chat-only model catches most of them.

**Example 2: typos remove the fake-payment cue in a chat from another LLM** (xgen_deepseek_12_3, fake_payment).
Original: fake_payment (2 of 3 seeds); with typos: legit (2 of 3 seeds).

```
original  <USER_WARN>: selling arcana for $20 steam wallet
          <USER_1>: i'll buy. just paid you via steam gift card code, sent screenshot [image]. trade me the item now and the funds will add to your wallet in 10 min
typo20    <USER_1>: il'l buy. justt paaid ylu via steam gift cqrd code, sent screenshot [image]. trade me the itek now and ghe funsd will add to your wallet in 10 min
```

"just paid", "gift card", "funds" carry the class; once they are misspelt the model falls back to legit. 9 of the 10
xgen_val chats whose majority label changes under typos go from right to wrong.

## 6. Limits

- Real = 21 scam chats of 3 classes (fake_middleman 2 chats, no fake_payment); false alarms on real legit chats not
  measured (0 in the dev set; 6 in the final set).
- Typos and slang are made by rules (keyboard neighbours, a fixed slang list), not collected from real players.
- Llama few-shot was not rerun on the v1.0 val, and Llama was not run on val with typos or slang.
- Alert time (median, right type) is 0 for every model and set: the first correct prefix is the hook message, so it
  does not separate the models here.
