# Events ablation: chat + events (`deberta_v1_lr2e5`) vs chat only (`deberta_v1_lr2e5_noev`)

Seeds [42, 43, 44]; mean ± sd (sample sd) over seeds; delta = chat + events - chat only, paired by seed.
Counts (false alarms, scams found) are numbers of chats; rates and F1 are 0-1.

## val

| slice | metric | n chats | chat + events | chat only | delta |
|---|---|---|---|---|---|
| all | alert_time_median_exact | 497 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| all | chat_macro_f1 | 757 | 0.999 ± 0.001 | 0.996 ± 0.003 | 0.003 ± 0.004 |
| all | legit_false_alarms | 259 | 1.3 ± 0.6 | 4.0 ± 3.5 | -2.7 ± 2.9 |
| class=fake_middleman | chat_f1 | 121 | 0.999 ± 0.002 | 0.997 ± 0.005 | 0.001 ± 0.006 |
| class=fake_middleman | chat_recall | 121 | 0.997 ± 0.005 | 0.997 ± 0.005 | 0.000 ± 0.008 |
| class=fake_payment | chat_f1 | 103 | 0.998 ± 0.003 | 0.992 ± 0.003 | 0.006 ± 0.006 |
| class=fake_payment | chat_recall | 103 | 1.000 ± 0.000 | 0.997 ± 0.006 | 0.003 ± 0.006 |
| class=impersonation | chat_f1 | 138 | 1.000 ± 0.000 | 0.995 ± 0.006 | 0.005 ± 0.006 |
| class=impersonation | chat_recall | 138 | 1.000 ± 0.000 | 0.993 ± 0.013 | 0.007 ± 0.013 |
| class=legit | chat_f1 | 259 | 1.000 ± 0.000 | 0.997 ± 0.001 | 0.003 ± 0.001 |
| class=legit | chat_recall | 259 | 1.000 ± 0.000 | 0.996 ± 0.000 | 0.004 ± 0.000 |
| class=phishing | chat_f1 | 136 | 1.000 ± 0.000 | 0.999 ± 0.002 | 0.001 ± 0.002 |
| class=phishing | chat_recall | 136 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.000 ± 0.000 |
| length=long 21+ | chat_macro_f1 | 59 | 1.000 ± 0.000 | 0.969 ± 0.037 | 0.031 ± 0.037 |
| length=long 21+ | legit_false_alarm_rate | 27 | 0.025 ± 0.021 | 0.049 ± 0.021 | -0.025 ± 0.021 |
| length=long 21+ | scam_recall_exact | 32 | 1.000 ± 0.000 | 0.979 ± 0.036 | 0.021 ± 0.036 |
| length=normal 6-20 | chat_macro_f1 | 459 | 0.999 ± 0.002 | 0.997 ± 0.003 | 0.002 ± 0.004 |
| length=normal 6-20 | legit_false_alarm_rate | 151 | 0.002 ± 0.004 | 0.013 ± 0.018 | -0.011 ± 0.014 |
| length=normal 6-20 | scam_recall_exact | 308 | 0.999 ± 0.002 | 0.997 ± 0.003 | 0.002 ± 0.005 |
| length=short 1-5 | chat_macro_f1 | 239 | 1.000 ± 0.000 | 0.999 ± 0.002 | 0.001 ± 0.002 |
| length=short 1-5 | legit_false_alarm_rate | 81 | 0.004 ± 0.007 | 0.008 ± 0.014 | -0.004 ± 0.007 |
| length=short 1-5 | scam_recall_exact | 158 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.000 ± 0.000 |
| offer=no offer | legit_false_alarm_rate | 40 | 0.000 ± 0.000 | 0.008 ± 0.014 | -0.008 ± 0.014 |
| offer=no offer | recall_fake_middleman | 60 | 0.994 ± 0.010 | 0.994 ± 0.010 | 0.000 ± 0.017 |
| offer=no offer | recall_fake_payment | 56 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.000 ± 0.000 |
| offer=with offer | legit_false_alarm_rate | 219 | 0.006 ± 0.003 | 0.017 ± 0.013 | -0.011 ± 0.011 |
| offer=with offer | recall_fake_middleman | 61 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.000 ± 0.000 |
| offer=with offer | recall_fake_payment | 47 | 1.000 ± 0.000 | 0.993 ± 0.012 | 0.007 ± 0.012 |

## xgen_val

| slice | metric | n chats | chat + events | chat only | delta |
|---|---|---|---|---|---|
| all | alert_time_median_exact | 83 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| all | chat_macro_f1 | 167 | 0.809 ± 0.004 | 0.824 ± 0.017 | -0.015 ± 0.020 |
| all | legit_false_alarms | 55 | 3.7 ± 1.2 | 8.7 ± 7.4 | -5.0 ± 6.2 |
| class=fake_middleman | chat_f1 | 22 | 0.850 ± 0.064 | 0.868 ± 0.042 | -0.018 ± 0.022 |
| class=fake_middleman | chat_recall | 22 | 0.742 ± 0.095 | 0.803 ± 0.069 | -0.061 ± 0.052 |
| class=fake_payment | chat_f1 | 31 | 0.810 ± 0.028 | 0.820 ± 0.060 | -0.010 ± 0.059 |
| class=fake_payment | chat_recall | 31 | 0.806 ± 0.065 | 0.774 ± 0.112 | 0.032 ± 0.065 |
| class=impersonation | chat_f1 | 21 | 0.786 ± 0.016 | 0.775 ± 0.022 | 0.011 ± 0.038 |
| class=impersonation | chat_recall | 21 | 0.698 ± 0.027 | 0.683 ± 0.027 | 0.016 ± 0.027 |
| class=legit | chat_f1 | 55 | 0.820 ± 0.013 | 0.832 ± 0.039 | -0.012 ± 0.027 |
| class=legit | chat_recall | 55 | 0.976 ± 0.021 | 0.915 ± 0.056 | 0.061 ± 0.056 |
| class=phishing | chat_f1 | 38 | 0.781 ± 0.029 | 0.826 ± 0.051 | -0.045 ± 0.061 |
| class=phishing | chat_recall | 38 | 0.675 ± 0.040 | 0.833 ± 0.030 | -0.158 ± 0.046 |
| length=long 21+ | chat_macro_f1 | 2 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.000 ± 0.000 |
| length=long 21+ | legit_false_alarm_rate | 1 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| length=long 21+ | scam_recall_exact | 1 | 1.000 ± 0.000 | 1.000 ± 0.000 | 0.000 ± 0.000 |
| length=normal 6-20 | chat_macro_f1 | 107 | 0.877 ± 0.011 | 0.882 ± 0.016 | -0.004 ± 0.011 |
| length=normal 6-20 | legit_false_alarm_rate | 42 | 0.087 ± 0.027 | 0.206 ± 0.176 | -0.119 ± 0.149 |
| length=normal 6-20 | scam_recall_exact | 65 | 0.836 ± 0.009 | 0.887 ± 0.009 | -0.051 ± 0.009 |
| length=short 1-5 | chat_macro_f1 | 58 | 0.677 ± 0.023 | 0.717 ± 0.024 | -0.039 ± 0.032 |
| length=short 1-5 | legit_false_alarm_rate | 12 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| length=short 1-5 | scam_recall_exact | 46 | 0.572 ± 0.025 | 0.630 ± 0.043 | -0.058 ± 0.025 |

## real_test

| slice | metric | n chats | chat + events | chat only | delta |
|---|---|---|---|---|---|
| all | chat_macro_f1_all_39 | 39 | 0.492 ± 0.036 | 0.600 ± 0.055 | -0.109 ± 0.022 |
| all | chat_macro_f1_real_scams | 21 | 0.440 ± 0.042 | 0.553 ± 0.052 | -0.113 ± 0.009 |
| all | legit_false_alarms | 18 | 3.0 ± 0.0 | 3.7 ± 1.2 | -0.7 ± 1.2 |
| all | scams_found_exact | 21 | 11.0 ± 1.0 | 14.3 ± 1.5 | -3.3 ± 0.6 |
| class=fake_middleman | chat_f1 | 2 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| class=fake_middleman | chat_recall | 2 | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.000 ± 0.000 |
| class=impersonation | chat_f1 | 10 | 0.828 ± 0.024 | 0.863 ± 0.076 | -0.035 ± 0.074 |
| class=impersonation | chat_recall | 10 | 0.800 ± 0.000 | 0.833 ± 0.058 | -0.033 ± 0.058 |
| class=phishing | chat_f1 | 9 | 0.493 ± 0.126 | 0.796 ± 0.080 | -0.303 ± 0.046 |
| class=phishing | chat_recall | 9 | 0.333 ± 0.111 | 0.667 ± 0.111 | -0.333 ± 0.000 |
| length=long 21+ | legit_false_alarm_rate | 2 | 0.000 ± 0.000 | 0.167 ± 0.289 | -0.167 ± 0.289 |
| length=long 21+ | scam_recall_exact | 4 | 0.250 ± 0.000 | 0.250 ± 0.000 | 0.000 ± 0.000 |
| length=normal 6-20 | legit_false_alarm_rate | 16 | 0.188 ± 0.000 | 0.208 ± 0.036 | -0.021 ± 0.036 |
| length=normal 6-20 | scam_recall_exact | 9 | 0.704 ± 0.064 | 0.778 ± 0.000 | -0.074 ± 0.064 |
| length=short 1-5 | scam_recall_exact | 8 | 0.458 ± 0.072 | 0.792 ± 0.191 | -0.333 ± 0.144 |

## Events in the data

| set | class | n_chats | share_with_any_event | share_with_trade_offer |
|---|---|---|---|---|
| train | all | 3464 | 0.851 | 0.494 |
| train | fake_middleman | 466 | 1.0 | 0.457 |
| train | fake_payment | 480 | 0.69 | 0.475 |
| train | impersonation | 470 | 1.0 | 0.0 |
| train | legit | 1490 | 0.936 | 0.852 |
| train | phishing | 558 | 0.514 | 0.0 |
| val | all | 757 | 0.865 | 0.432 |
| val | fake_middleman | 121 | 1.0 | 0.504 |
| val | fake_payment | 103 | 0.757 | 0.456 |
| val | impersonation | 138 | 1.0 | 0.0 |
| val | legit | 259 | 0.927 | 0.846 |
| val | phishing | 136 | 0.574 | 0.0 |
| xgen_val | all | 167 | 0.0 | 0.0 |
| xgen_val | fake_middleman | 22 | 0.0 | 0.0 |
| xgen_val | fake_payment | 31 | 0.0 | 0.0 |
| xgen_val | impersonation | 21 | 0.0 | 0.0 |
| xgen_val | legit | 55 | 0.0 | 0.0 |
| xgen_val | phishing | 38 | 0.0 | 0.0 |
| real_test | all | 39 | 0.0 | 0.0 |
| real_test | fake_middleman | 2 | 0.0 | 0.0 |
| real_test | impersonation | 10 | 0.0 | 0.0 |
| real_test | legit | 18 | 0.0 | 0.0 |
| real_test | phishing | 9 | 0.0 | 0.0 |

## Verdict (rule in events_ablation_rule.md)

1. real_test: delta F1 on real scams -0.113 ± 0.009, delta legit alarms -0.7 ± 1.2 /18 -> events HURT on real chats: drop them
   val: delta chat macro-F1 0.003 ± 0.004 -> no clear gain
   xgen_val: delta chat macro-F1 -0.015 ± 0.020 -> no clear gain
2. no clear gain from events even on val: the model does not need them
3. val legit chats without a trade offer (n=40): false-alarm rate chat + events 0.000 ± 0.000 vs chat only 0.008 ± 0.014 -> no sign of the 'no offer -> scam' shortcut
