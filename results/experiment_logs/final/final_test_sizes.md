# Final real test set: sizes

- Input: `data/samples/real_test/final_test_v1.jsonl` (sha256 153093e593b941a8)
- 21 chats, 1891 prefixes; 34-225 messages per chat, median 75
- Prefixes cut to the last 512 tokens (microsoft/deberta-v3-base): 1160
- Links in the prefixes: neutral <LINK>
- Kept apart from the dev set (`real_test`)

| label | chats | prefixes |
|---|---:|---:|
| fake_middleman | 11 | 912 |
| fake_payment | 3 | 263 |
| impersonation | 1 | 41 |
| legit | 6 | 675 |
