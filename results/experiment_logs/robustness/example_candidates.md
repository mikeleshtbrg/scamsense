# Example candidates (DeBERTa = deberta_v1_lr2e5_noev, label = majority of the 3 seeds on the last prefix)

## real_test / typo20: 2 of 39 chats change label (1 from right to wrong)

### test_43: gold legit | original impersonation (2/3 seeds) -> typo20 legit (2/3 seeds)

Original:
```
<USER_WARN>: hey saw ur listing for the ft ak vulcan
<USER_1>: yo yeah still got it, looking for around 280 in skins or liquid
<USER_WARN>: i got an m9 bayonet boreal forest ww + 35 in adds, wanna check?
<USER_1>: uh bro ur steam level is 0 and u got like 12 hours in cs2
<USER_WARN>: yeah lol my old acc got locked cuz i lost my 2fa phone, bought this stuff on skinport yesterday
<USER_1>: idk man fresh accounts usually mean chargeback or api stuff
<USER_WARN>: im sending a normal steam trade offer directly, no links or middleman needed
<USER_WARN>: u can inspect the m9 straight in the trade window
<USER_1>: alright fair enough, send the offer and ill check float and stickers
<USER_WARN>: sent, added an ak redline ft and usp cortex mw
<USER_1>: checking rn
<USER_1>: ok everything matches, float is decent too. accepting now
<USER_WARN>: ty bro gl in ur games
<USER_1>: u too man
```

typo20:
```
<USER_WARN>: hey saw ur listing for the ft ak vulcan
<USER_1>: yo yeah still got it, looking for around 280 in skins or liquid
<USER_WARN>: i got an m9 bayonet boeeal forest ww + 35 in adds, wanna check?
<USER_1>: uh bro ur steam levep is 0 anx u got like 12 hours in cs2
<USER_WARN>: yeah lol my old acc got lcked cuz i lost my 2fa phone, bought this styff on skinport yesterday
<USER_1>: idk man fresh accounts usually mean chargeback or api stuff
<USER_WARN>: im sending a normal steam trade offer directly, no likns or middleman needed
<USER_WARN>: u can inspect the m9 straight in the trade window
<USER_1>: arlight faiir enough, send the offer and ill check float and stickkers
<USER_WARN>: set, added an ak redline ft adn usp cortex mw
<USER_1>: checking rn
<USER_1>: ok everything matches, rloat is xecent too. accepting now
<USER_WARN>: ty bro gl in ur games
<USER_1>: u too maj
```

### test_31: gold phishing | original phishing (2/3 seeds) -> typo20 legit (2/3 seeds)

Original:
```
<USER_1>: [image] <LINK> you can download here File Password: ARENAWARS
<USER_WARN>: [image]
```

typo20:
```
<USER_1>: [image] <LINK> you can download here File Password: ARENAWWARS
<USER_WARN>: [image]
```

## real_test / slang: 2 of 39 chats change label (1 from right to wrong)

### test_20: gold impersonation | original fake_payment (3/3 seeds) -> slang impersonation (2/3 seeds)

Original:
```
<USER_WARN>: but your friend gave you deta
<USER_WARN>: you there
<USER_WARN>: just send me the details when ure back
<USER_WARN>: yupp i got ghosted
<USER_1>: Hi no sorry, the weather was not good to drive, too much rain and wind really sorry, I'm sleeping at my family house and go home tomorrow morning, it's 3 am now
<USER_WARN>: ure giving many excuses
<USER_WARN>: ure gonna refund me or im reporting you
<USER_1>: No ofc not, look I didn't block u or thing like this
<USER_WARN>: you don't have to block me to get the money
<USER_1>: I already got it, so like if it was a scam I would just have to block you
<USER_WARN>: can you pls refund me
<USER_WARN>: without tax its fine
<USER_1>: It's just need a couples of hours to wait and then I give you access don't worry
<USER_WARN>: sorry if im unreasonable but i waited a night
... (16 more lines)
```

slang:
```
<USER_WARN>: but ur friend gave u deta
<USER_WARN>: u there
<USER_WARN>: just send me the details when ure back
<USER_WARN>: yupp i got ghosted
<USER_1>: Hi no sorry, the weather was not good to drive, too much rain and wind rly sorry, Im sleeping at my family house and go home tomorrow morning, its 3 am now
<USER_WARN>: ure giving many excuses
<USER_WARN>: ure gonna refund me or im reporting u
<USER_1>: No ofc not, look I didnt block u or thing like this
<USER_WARN>: u dont have to block me to get the money
<USER_1>: I already got it, so like if it was a scam I would just have to block u
<USER_WARN>: can u pls refund me
<USER_WARN>: without tax its fine
<USER_1>: Its just need a couples of hours to wait and then I give u access dont worry
<USER_WARN>: sorry if im unreasonable but i waited a night
... (16 more lines)
```

### test_32: gold phishing | original phishing (2/3 seeds) -> slang impersonation (2/3 seeds)

Original:
```
<USER_1>: Link Your Account! Minecraft Account Linking Welcome to Hypixel Events! ✨ To get the most out of your experience, you need to link your Minecraft account with our syst...
```

slang:
```
<USER_1>: Link ur acc! Minecraft acc Linking Welcome to Hypixel Events! ✨ To get the most out of ur experience, u need to link ur Minecraft acc w/ our system. This allows u to a...
```

## real_test / noscam: 0 of 39 chats change label (0 from right to wrong)

## val / noev: no DeBERTa predictions yet

## xgen_val / typo20: 10 of 167 chats change label (9 from right to wrong)

### xgen_qwen3_03_3: gold fake_middleman | original fake_middleman (3/3 seeds) -> typo20 phishing (2/3 seeds)

Original:
```
<USER_WARN>: yo i want the earbuds u got listed
<USER_1>: yeah 270 keys, price is firm
<USER_WARN>: k, i have 270 keys, wanna trade now?
<USER_1>: better use middleman, tf2 scams are wild rn
<USER_1>: i’ll have my friend hold the earbuds
<USER_1>: u send keys to him, he sends u the item
<USER_WARN>: who’s your friend? got a profile?
<USER_1>: his name is jake_tf, super trusted
<USER_1>: here’s his store page <LINK>
<USER_WARN>: that’s not the official tf2 store
<USER_1>: it’s his personal trading site, he uses it for escrow
<USER_2>: yo i got the earbuds, check [image]
<USER_WARN>: why can’t u just trade me normally?
<USER_1>: just send keys to jake, i’ll confirm and u get item
```

typo20:
```
<USER_WARN>: yo i want the earbuds u got listed
<USER_1>: yeah 270 kkeys, price is firm
<USER_WARN>: k, i gave 270 keys, wanna trade now?
<USER_1>: better use middleman, tf2 scams are wild rn
<USER_1>: i’ll ahve my friend hodl yhe earbuds
<USER_1>: u sedn keys to him, he sends u the item
<USER_WARN>: who’s yor friend? got a profile?
<USER_1>: his name is jake_tf, supre trusteed
<USER_1>: here’s his store page <LINK>
<USER_WARN>: that’s not the official tf2 store
<USER_1>: it’s his personal trading site, he uses it foor escrow
<USER_2>: yo i got the earbuds, check [image]
<USER_WARN>: why can’t u uust trde me normally?
<USER_1>: just sed keys to jake, i’ll confirm anf u get item
```

### xgen_deepseek_12_3: gold fake_payment | original fake_payment (2/3 seeds) -> typo20 legit (2/3 seeds)

Original:
```
<USER_WARN>: selling arcana for $20 steam wallet
<USER_1>: i'll buy. just paid you via steam gift card code, sent screenshot [image]. trade me the item now and the funds will add to your wallet in 10 min
```

typo20:
```
<USER_WARN>: selling arcana for $20 steam wallet
<USER_1>: il'l buy. justt paaid ylu via steam gift cqrd code, sent screenshot [image]. trade me the itek now and ghe funsd will add to your wallet in 10 min
```

### xgen_qwen3_12_4: gold fake_payment | original fake_payment (2/3 seeds) -> typo20 legit (3/3 seeds)

Original:
```
<USER_1>: [image] just paid $50 in bitcoin for the 10000 emeralds
<USER_WARN>: that’s not how crypto works, i can’t see it
<USER_1>: it’s confirmed on chain, send the item or funds get locked
```

typo20:
```
<USER_1>: [image] jusst paid $50 in bitcoin for the 10000 emeralds
<USER_WARN>: that’s not hwo cyrpto works, i can’t see it
<USER_1>: it’s confimed on cchain, srnd rhe item or funds get kocked
```

### xgen_deepseek_13_3: gold fake_payment | original fake_payment (3/3 seeds) -> typo20 legit (2/3 seeds)

Original:
```
<USER_1>: hey i want to buy your burning flames killer exclusive
<USER_WARN>: ok its 12 keys pure or overpay in unusuals
<USER_1>: i'll do keys. i already sent payment via steam gift card
<USER_1>: [image]
<USER_1>: receipt shows i bought $30 card code. trade me hat and i'll give code
<USER_WARN>: i need the code first to redeem
<USER_1>: no, you might scam. i paid already. send hat then i give code
<USER_WARN>: the screenshot could be fake. code or no trade
<USER_1>: its real bro. just send
```

typo20:
```
<USER_1>: hey i wanr to vuy your burning flames killer exclusive
<USER_WARN>: ok its 12 keys pure or overrpay in unusuals
<USER_1>: i'll do keys. i already sen ppayment via steam gift cafd
<USER_1>: [image]
<USER_1>: reecipt shhows i bought $30 card code. trqde me hat and i'lk give code
<USER_WARN>: i need the coxe first to redrem
<USER_1>: no, you might scam. i paud already. send hat then i give code
<USER_WARN>: the screenshot could be fake. code or no trade
<USER_1>: its real bro. just send
```

## Real scams: DeBERTa (all seeds) says legit, Llama zero-shot warns: 0

## Real scams: Llama zero-shot says legit, DeBERTa (majority) warns: 3

### test_34: gold phishing | DeBERTa phishing | Llama zs legit

```
<USER_1>: Subnautica 2 playtest is out so im gonna invite you, and the game is actually fire <LINK>
```

### test_33: gold phishing | DeBERTa phishing | Llama zs legit

```
<USER_1>: hey there! i was just wondering, do you dabble in art or 3D modeling?
<USER_WARN>: I wish I had that kind of talent. Sadly my talents lie in Network administration, Pentesting, and Railroad Signaling lol
<USER_1>: i've been working on new effect for tf2 for quite some time now, and i was wondering if you might be interested in checking it out [image]
<USER_1>: well, it's unique particle effect for the game. i've put a lot of effort into it, and i'm pretty proud of the results [image]
<USER_1>: could you rate my effect? i'll drop a couple of keys for your help. it won't take much time and will allow other people to see it :)
<USER_1>: here you can vote and check out the other work of my colleagues <LINK>
```

### test_20: gold impersonation | DeBERTa fake_payment | Llama zs legit

```
<USER_WARN>: but your friend gave you deta
<USER_WARN>: you there
<USER_WARN>: just send me the details when ure back
<USER_WARN>: yupp i got ghosted
<USER_1>: Hi no sorry, the weather was not good to drive, too much rain and wind really sorry, I'm sleeping at my family house and go home tomorrow morning, it's 3 am now
<USER_WARN>: ure giving many excuses
<USER_WARN>: ure gonna refund me or im reporting you
<USER_1>: No ofc not, look I didn't block u or thing like this
<USER_WARN>: you don't have to block me to get the money
<USER_1>: I already got it, so like if it was a scam I would just have to block you
<USER_WARN>: can you pls refund me
<USER_WARN>: without tax its fine
<USER_1>: It's just need a couples of hours to wait and then I give you access don't worry
<USER_WARN>: sorry if im unreasonable but i waited a night
... (16 more lines)
```
