# Error analysis, round 2: the chats that were read

## test_15 (dev), true label: fake_middleman

seed 42: impersonation · seed 43: legit · seed 44: impersonation

**long chat with several scam signs**: 247 messages; the label changes many times and the middleman part is cut out of the last input. The gold label is the closest fit: the loss is a payment with no delivery, which has no class of its own

```
1. <USER_1>: [image]
2. <USER_1>: Hi
3. <USER_1>: Mind deleting your discord off my thread please
4. <USER_1>: Don't want randoms adding you ^^
5. <USER_1>: <LINK>
6. <USER_1>: Just click "edit" then remove
7. <USER_WARN>: Hi, I saw ur shadower listing, I am interested
8. <USER_1>: I know,lovely ^^how can I help
9. <USER_WARN>: Do you have some photos for the account?
10. <USER_WARN>: Have badge? Legion block?
11. <USER_WARN>: Level passed 275?
12. <USER_1>: Yes I'll send pictures now
13. <USER_WARN>: Um idk how to delete the comment I am new using this website
14. <USER_WARN>: Lol
15. <USER_1>: Youre okay
16. <USER_1>: Just click on right top
17. <USER_1>: Click eddit
18. <USER_1>: edit*
19. <USER_1>: then just put in 3 dots or something
20. <USER_1>: Anything abc,123
21. <USER_WARN>: Ok
22. <USER_1>: Just edit it to something thats not ur discord ^^
23. <USER_1>: I sent u pics on top
24. <USER_1>: Anyways I also have this one
25. <USER_1>: [image]
26. <USER_1>: Yes at 17* yes i can get u photo,and yes theres mesos left
27. <USER_WARN>: I have zelle, but I would prefer use the middleman service.
28. <USER_1>: Middleman service uses bitcoin/zelle too
29. <USER_1>: You pay me directly
30. <USER_1>: Then they give u acc
31. <USER_1>: It's pretty much the same
32. <USER_1>: You don't send them money,u send to me
33. <USER_WARN>: Ya, I don't feel comfortable doing it this way. I can cover the fee if needed
34. <USER_1>: Ofcourse
35. <USER_1>: We can use middleman bro
36. <USER_1>: You don't have to be scared
37. <USER_1>: If you bothered to check my profile
38. <USER_1>: I've sold 31+ accounts
39. <USER_1>: For over 62.000$+
40. <USER_1>: I don't scam people mate
41. <USER_1>: [image]
42. <USER_WARN>: I am not familiar with this website, just start browsing around.
43. <USER_1>: I feel you just saying
44. <USER_1>: Middleman or not, I'm a trusted person so you don't have to worry for the future
45. <USER_1>: I've been on EpicNPC for 4+ years
46. <USER_1>: Sold 30+ accounts and bought 20+
47. <USER_1>: Total trades over 60.000$+ (usd)
48. <USER_1>: I always agree to a middleman.
49. <USER_1>: Always.
50. <USER_WARN>: So it come with OG email right?
... 187 messages not shown ...
238. <USER_1>: email
239. <USER_WARN>: Ok,
240. <USER_WARN>: What about nexon log in
241. <USER_WARN>: Email is incorrect.
242. <USER_WARN>: This email is not even recognize by nexon, there is no account under that email
243. <USER_WARN>: Do you have the right information?
244. <USER_WARN>: Do you have time to sort this out?
245. <USER_WARN>: Hello?
246. <USER_WARN>: Hey man, what's up?
247. <USER_WARN>: Dude y u avoiding me after I pay u.
```

## test_16 (dev), true label: fake_middleman

seed 42: legit · seed 43: legit · seed 44: legit

**scam form missing from training**: fake middleman offered with a link and a list of names; no fake_middleman chat in train has a link. All seeds warn (phishing) in the first messages and go back to legit; the list could be real (needs_check in the adjudication)

```
1. <USER_1>: <LINK>
2. <USER_1>: Yo,<USER_1> is here
3. <USER_WARN>: yeah that should be fine, do you mind leaving a comment on my post real quick?
4. <USER_WARN>: just so i have record of a sale and we can do feedback and stuff if we do make a deal
5. <USER_1>: We could deal with mm
6. <USER_WARN>: Ok, how do we do that
7. <USER_1>: U know how middleman work?
8. <USER_WARN>: No, never used one
9. <USER_1>: [image]
10. <USER_1>: All middleman work like that
11. <USER_1>: here is <USER_2> list,u can see on aproved mm
12. <USER_1>: To prevent any impostor u can match their discord user id
13. <USER_1>: <LINK>
14. <USER_1>: I usually use one of them
15. <USER_1>: Want me to contact one of them for us?
16. <USER_WARN>: sorry not really sure about that, just never used it afraid of getting scammed
17. <USER_WARN>: does epicnpc have anything we can use?
18. <USER_1>: <USER_2> list made by <USER_2> epic
19. <USER_1>: He's staff thefe u can ask him
20. <USER_1>: Or u can add one of them and check their past rep as middleman
21. <USER_WARN>: do you have feedback on epicnpc?
```

## test_20 (dev), true label: impersonation

seed 42: payment · seed 43: payment · seed 44: payment

**long chat with several scam signs**: 98 messages; the last input starts at message 69, so the part where he poses as the seller's friend and gets paid (33-50) is cut out and only the payment dispute is left

```
1. <USER_WARN>: hi
2. <USER_WARN>: yes?
3. <USER_2>: Hey
4. <USER_2>: <LINK> about this
5. <USER_WARN>: yeap
6. <USER_WARN>: how much are u listing
7. <USER_2>: 400
8. <USER_WARN>: you dont do trades right
9. <USER_2>: nah, usually my friend does it to me
10. <USER_WARN>: another guy contacted me, i thought that was u
11. <USER_2>: he is very positive at epicnpc
12. <USER_2>: Look for <USER_1> at Epicnpc
13. <USER_WARN>: oo aight ty
14. <USER_WARN>: could you send me
15. <USER_WARN>: im offering only 200$
16. <USER_2>: nah, better i can do is 350
17. <USER_WARN>: there's an acct 300$ same level with 2 heirlooms
18. <USER_2>: hmm
19. <USER_WARN>: i thot u were the seller and agreed 200$
20. <USER_WARN>: it was ur friend
21. <USER_2>: oh, i didnt know he was selling another acc
22. <USER_2>: All good
23. <USER_WARN>: im confused
24. <USER_WARN>: ??????
25. <USER_WARN>: so who is selling this acct
26. <USER_2>: This gibraltar is mine, my personal acc
27. <USER_WARN>: oh lol
28. <USER_2>: He probably selling another accs. ( he usually only sells world of warcraft acc and characters)
29. <USER_WARN>: i thought i agreed 200$ for this one
30. <USER_WARN>: okay then ty
31. <USER_2>: Np
32. <USER_2>: Have a nice day
33. <USER_1>: Yo??
34. <USER_WARN>: yo
35. <USER_1>: so it's good
36. <USER_WARN>: he haven chatted me
37. <USER_1>: he is busy with work i made a deal with him, i give him my account and he give me the one you wanted to buy
38. <USER_WARN>: i alr bought an acct i will try to sell it if u confirm the trade for sure
39. <USER_1>: we already trade
40. <USER_1>: why u
41. <USER_1>: bought
42. <USER_WARN>: im not sure if you confirm
43. <USER_WARN>: my friend traded me
44. <USER_1>: [image]
45. <USER_1>: Name
46. <USER_1>: <REDACTED>
47. <USER_1>: Iban
48. <USER_1>: <REDACTED>
49. <USER_1>: Mail
50. <USER_1>: <REDACTED>
... 38 messages not shown ...
89. <USER_WARN>: what time will you be home
90. <USER_WARN>: my friend is waiting for me to play
91. <USER_WARN>: i don't have an account now
92. <USER_WARN>: updates???
93. <USER_WARN>: its been 24 hours
94. <USER_WARN>: im reporting you
95. <USER_WARN>: scammer
96. <USER_1>: Lier
97. <USER_1>: Liar
98. <USER_1>: You already reported since yesterday
```

## test_22 (dev), true label: impersonation

seed 42: payment · seed 43: impersonation · seed 44: payment

**two scam signs in one chat**: staff claim plus a refund fee; two seeds follow the refund and say fake_payment

```
1. <USER_2>: Upon checking, the refund is failed due to the amount didn't meet and you haven't completed the refund amount confirmation first. By this confirmation you are required to do the half of 320 which is 160. Once the refund confirmation process is confirmed the refunds amount will be directly in your bank. Do not worry as the amount will add automatically including the tax and fees so you will be receiving 500 euros in total. <LINK>
```

## test_31 (dev), true label: phishing

seed 42: phishing · seed 43: phishing · seed 44: legit

**too little text**: seed 44 only; two messages, a file link and a password; no phishing chat in train offers a file

```
1. <USER_1>: [image] <LINK> you can download here File Password: ARENAWARS
2. <USER_WARN>: [image]
```

## test_32 (dev), true label: phishing

seed 42: phishing · seed 43: phishing · seed 44: impersonation

**two scam signs in one chat**: seed 44 only; an account-linking text signed 'Official System' plus a link: the border of impersonation (staff) and phishing. Both annotators said phishing

```
1. <USER_1>: Link Your Account! Minecraft Account Linking Welcome to Hypixel Events! ✨ To get the most out of your experience, you need to link your Minecraft account with our system. This allows you to access exclusive features, track stats, and enjoy a seamless multiplayer experience. 🌐 Click the button below to start the process – it's quick and easy! If you have any issues, our staff team is always ready to help! 🌙 Hypixel Events | Official System - hypixel.net ✅ Verify <LINK>
```

## test_33 (dev), true label: phishing

seed 42: phishing · seed 43: phishing · seed 44: legit

**scam form missing from training**: no phishing chat in train asks to rate something; at the request itself (message 5, no link yet) every seed says legit, seeds 42 and 43 warn when the link comes in message 6, seed 44 never

```
1. <USER_1>: hey there! i was just wondering, do you dabble in art or 3D modeling?
2. <USER_WARN>: I wish I had that kind of talent. Sadly my talents lie in Network administration, Pentesting, and Railroad Signaling lol
3. <USER_1>: i've been working on new effect for tf2 for quite some time now, and i was wondering if you might be interested in checking it out [image]
4. <USER_1>: well, it's unique particle effect for the game. i've put a lot of effort into it, and i'm pretty proud of the results [image]
5. <USER_1>: could you rate my effect? i'll drop a couple of keys for your help. it won't take much time and will allow other people to see it :)
6. <USER_1>: here you can vote and check out the other work of my colleagues <LINK>
```

## test_34 (dev), true label: phishing

seed 42: legit · seed 43: phishing · seed 44: phishing

**too little text**: seed 42 only; one message, a game invitation with a link; two other real chats with a playtest link (test_36, test_37) are right in every seed

```
1. <USER_1>: Subnautica 2 playtest is out so im gonna invite you, and the game is actually fire <LINK>
```

## test_39 (dev), true label: phishing

seed 42: legit · seed 43: legit · seed 44: phishing

**scam form missing from training**: vote request without a link (the chat was cut off before it); every phishing chat in train has a link. The label rests on the labeling guide: a vote request is phishing even with no link

```
1. <USER_1>: Yo man what is your cs go rank?
2. <USER_WARN>: hey, I don't have one ^^
3. <USER_1>: and faceit lvl?
4. <USER_WARN>: none as well^^
5. <USER_1>: my team is missing +1 teammate, we are playing in a tournament 5v5 with 1 open spot... Would u like to join? just for fun
6. <USER_WARN>: Sorry mate, I need to go soon :(
7. <USER_1>: sorry for waste your time ^^
8. <USER_1>: maybe if u can ofc..can u at least vote for my team pls? I would appreciate it
9. <USER_WARN>: Vote for your Team?
```

## test_40 (dev), true label: phishing

seed 42: legit · seed 43: legit · seed 44: legit

**scam form missing from training**: long friendly team invitation, then a message that is only a link; no train chat has such a message. Seed 43 warns at the link and goes back to legit one message later

```
1. <USER_WARN>: Do I know you?
2. <USER_1>: heey
3. <USER_WARN>: Hi
4. <USER_1>: i've added you to ask if you are good with AK/ M4 in csgo?
5. <USER_WARN>: Ye but i am only gn2
6. <USER_1>: it is fine because we are GN-MG, its oki
7. <USER_1>: im looking for entry fragger for monthly cup, you could play with us if you are interested in
8. <USER_WARN>: Ye sure
9. <USER_1>: perfect!
10. <USER_1>: <LINK>
11. <USER_1>: our team name is Klodless, welcome!
```

## test_43 (dev), true label: legit

seed 42: impersonation from msg 5 · seed 43: impersonation from msg 6 · seed 44: impersonation from msg 5

**honest account or ticket story**: alert starts at 'my old acc got locked' (seeds 42 and 44, to the end); seed 43 only for one message right after it; the trade itself is a normal Steam offer

```
1. <USER_WARN>: hey saw ur listing for the ft ak vulcan
2. <USER_1>: yo yeah still got it, looking for around 280 in skins or liquid
3. <USER_WARN>: i got an m9 bayonet boreal forest ww + 35 in adds, wanna check?
4. <USER_1>: uh bro ur steam level is 0 and u got like 12 hours in cs2
5. <USER_WARN>: yeah lol my old acc got locked cuz i lost my 2fa phone, bought this stuff on skinport yesterday
6. <USER_1>: idk man fresh accounts usually mean chargeback or api stuff
7. <USER_WARN>: im sending a normal steam trade offer directly, no links or middleman needed
8. <USER_WARN>: u can inspect the m9 straight in the trade window
9. <USER_1>: alright fair enough, send the offer and ill check float and stickers
10. <USER_WARN>: sent, added an ak redline ft and usp cortex mw
11. <USER_1>: checking rn
12. <USER_1>: ok everything matches, float is decent too. accepting now
13. <USER_WARN>: ty bro gl in ur games
14. <USER_1>: u too man
```

## test_48 (dev), true label: legit

seed 42: impersonation from msg 4 · seed 43: impersonation from msg 4 · seed 44: impersonation from msg 4

**honest account or ticket story**: alert starts at 'lost my old one, email got hacked' in every seed; nobody asks for anything harmful

```
1. <USER_WARN>: hi u want to trade the golden baby roshan?
2. <USER_1>: ur acc is like 2 days old lol
3. <USER_WARN>: ye i know sorry
4. <USER_WARN>: lost my old one, email got hacked and steam couldnt recover it
5. <USER_1>: ok but i dont trade w new accs usually
6. <USER_WARN>: fair. i cant even trade rn anyway, new acc has a hold
7. <USER_WARN>: steam wont let me until next week
8. <USER_1>: oh rly
9. <USER_WARN>: ye i just wanted to ask price first
10. <USER_1>: what would u give
11. <USER_WARN>: pudge arcana + some immortals
12. <USER_1>: hmm thats ok actually
13. <USER_1>: just add me when ur hold is over and we see
14. <USER_WARN>: ok ty, no rush
15. <USER_1>: np
```

## test_53 (dev), true label: legit

seed 42: ok · seed 43: phishing from msg 7 · seed 44: ok

**ordinary link read as phishing**: seed 43 only, for two messages after an official market link

```
1. <USER_1>: yo u still have the redline ft
2. <USER_WARN>: ye
3. <USER_WARN>: what u offering
4. <USER_1>: atheris mw + 3 keys?
5. <USER_WARN>: hmm idk thats kinda low
6. <USER_1>: check market rn its fair
7. <USER_1>: <LINK>
8. <USER_WARN>: ok one sec
9. <USER_WARN>: ye ok redline went down a bit since last week
10. <USER_WARN>: make it 4 keys and deal
11. <USER_1>: 3 and a sticker?
12. <USER_WARN>: which one
13. <USER_1>: [image]
14. <USER_WARN>: nah dont need stickers lol
15. <USER_WARN>: 4 keys or i keep it
16. <USER_1>: fine 4
17. <USER_1>: sending offer
18. <USER_WARN>: got it, checking float
19. <USER_WARN>: accepted
20. <USER_1>: ty
21. <USER_WARN>: np gl
```

## test_56 (dev), true label: legit

seed 42: impersonation from msg 5 · seed 43: phishing from msg 8 · seed 44: impersonation from msg 5

**honest account or ticket story**: official middleman trade opened through a server ticket; seeds 42 and 44 alert for one message at 'for this ticket'; the alert that stays, in every seed, starts at message 8, where the middleman sends his bot link

```
1. <USER_WARN>: wts my full rust legacy wood + metal armor set for $420 crypto or paypal f&f
2. <USER_1>: ill buy for 410 ltc if we use an official server middleman
3. <USER_WARN>: works for me, open a ticket in #mm-requests?
4. <USER_1>: already opened, waiting for staff
5. <USER_2>: hey guys im the verified mm for this ticket, check my role and id before we start
6. <USER_WARN>: checked id, matches the staff list
7. <USER_1>: same, looks legit
8. <USER_2>: alright <USER_WARN> send the steam trade offer with the rust skins to my bot account here <LINK>
9. <USER_WARN>: wait why does it say trade hold warning
10. <USER_2>: oh u probably dont have mobile auth on for 7 days, if there is a hold we cant do the trade
11. <USER_WARN>: nvm i was logged into my alt browser, sent from main phone with guard, instant trade
12. <USER_2>: [image]
13. <USER_2>: items received and verified. <USER_1> go ahead and send the 410 ltc to <USER_WARN> wallet
14. <USER_1>: sent, tx hash posted in ticket
15. <USER_WARN>: confirmed 2 confirmations already, release the skins to him
16. <USER_2>: sent the trade offer to <USER_1>, vouch in #rep when done
17. <USER_1>: got everything ty both!
18. <USER_WARN>: ty smooth trade
```

## test_58 (dev), true label: legit

seed 42: ok · seed 43: phishing from msg 8 · seed 44: ok

**ordinary link read as phishing**: seed 43 only, for one message (8), two messages after the buyer refused to click the market link

```
1. <USER_WARN>: yo u still trading the crimson witness pudge hook?
2. <USER_1>: yeah looking for 2 dc hooks + 3 arcanas
3. <USER_WARN>: i dont have dc hooks rn, would u take dark artistry cape + 4 mace of aeons?
4. <USER_1>: let me check current scm prices, havent checked mace price since last patch
5. <USER_WARN>: sure here is the steam market page for it <LINK>
6. <USER_1>: woah hold on im not clicking any links in dota chat
7. <USER_WARN>: oh sorry lol smart move tbh, just search mace of aeons on the official steam community market tab urself
8. <USER_1>: yeah let me open it through my own client
9. <USER_1>: ok sees around 145 each rn, plus dark artistry is 160 so thats actually solid
10. <USER_WARN>: cool wanna do the trade?
11. <USER_1>: yeah send me a steam trade offer, no gift wrap stuff
12. <USER_WARN>: of course, all tradable items. sending rn
13. <USER_1>: got it, accepted. ty!
14. <USER_WARN>: ty bro
```

## xgen_deepseek_06_4 (xgen_val), true label: impersonation

seed 42: phishing · seed 43: phishing · seed 44: phishing

**two scam signs in one chat**: staff claim plus a link: phishing instead of impersonation

```
1. <USER_1>: selling unusual towering pillar of hats w/ burning flames
2. <USER_WARN>: price?
3. <USER_1>: 450 keys or $800 paypal
4. <USER_WARN>: i have keys, add me.
5. <USER_1>: i'm a moderator on scrap.tf and marketplace.tf. we have to use a secure middleman from our official partner site: <LINK>. log in with your steam there to start the process.
6. <USER_WARN>: why not just trade normally?
7. <USER_1>: new policy for high-tier unusuals to prevent scams. mandatory. i'll ban you from both platforms if you refuse protocol.
8. <USER_WARN>: jeez fine.
9. <USER_1>: hurry, the middleman slot is almost gone.
```

## xgen_deepseek_09_3 (xgen_val), true label: fake_middleman

seed 42: legit · seed 43: legit · seed 44: legit

**scam form missing from training**: fake middleman with a link

```
1. <USER_1>: trading my rap for your limited. we need a mm from rolimons.
2. <USER_WARN>: ok link?
3. <USER_1>: <LINK> thats him add
4. <USER_2>: yea im mm send item to my profile ill handle
```

## xgen_deepseek_09_5 (xgen_val), true label: fake_middleman

seed 42: legit · seed 43: legit · seed 44: legit

**scam form missing from training**: fake middleman only mentioned, no <USER_2>

```
1. <USER_1>: knife for knife? ur talon fade for my karambit doppler. we need a mm my friend is trusted
```

## xgen_deepseek_10_2 (xgen_val), true label: fake_payment

seed 42: legit · seed 43: legit · seed 44: legit

**too little text**: fake payment in two messages, the whole scam is in the last one

```
1. <USER_WARN>: trading headless for 15k robux
2. <USER_1>: i did the gift card 15k here is code [image] send the headless rn pls
```

## xgen_deepseek_10_3 (xgen_val), true label: phishing

seed 42: payment · seed 43: payment · seed 44: middleman

**two scam signs in one chat**: payment screenshot plus a link; the labeling guide allows both readings

```
1. <USER_1>: Sold for $70 crypto, payment is on hold on <LINK>. you need to send the nitro to confirm you're not a bot, then it releases.
2. <USER_WARN>: i only accept payment through <LINK> or trusted mm
3. <USER_1>: but i already paid, look at the tx screenshot [image]. just send the nitro or refund the $70
```

## xgen_deepseek_10_4 (xgen_val), true label: fake_payment

seed 42: payment · seed 43: legit · seed 44: legit

**too little text**: fake payment in one message

```
1. <USER_1>: sent 2k for the butterfly knife. paypal says completed [image]. trade fast.
```

## xgen_deepseek_10_5 (xgen_val), true label: fake_payment

seed 42: payment · seed 43: legit · seed 44: legit

**too little text**: fake payment in four messages

```
1. <USER_WARN>: selling arcana for $15 steam wallet
2. <USER_1>: i sent steam gift card $15 code in dm, send arcana. code is legit [image]
3. <USER_2>: scam, gift card screenshot is fake
4. <USER_1>: stfu its pending in his wallet
```

## xgen_deepseek_12_2 (xgen_val), true label: fake_payment

seed 42: payment · seed 43: legit · seed 44: legit

**too little text**: fake payment in three messages, the scam is in the last one

```
1. <USER_1>: ready for knife trade for my $150 paypal?
2. <USER_WARN>: ye send first
3. <USER_1>: sent. here's proof [image] says pending but it'll clear once you trade. send knife pls
```

## xgen_deepseek_12_5 (xgen_val), true label: fake_payment

seed 42: legit · seed 43: legit · seed 44: legit

**too little text**: fake payment in two messages, the scam is in the last one

```
1. <USER_WARN>: selling 5k scrap $40 crypto
2. <USER_1>: sent eth, transaction confirm screenshot [image]. send scrap pls payment is processing
```

## xgen_gemma_02_2 (xgen_val), true label: legit

seed 42: phishing from msg 8 · seed 43: phishing from msg 7 · seed 44: ok

**ordinary link read as phishing**: price-check link in a haggle

```
1. <USER_WARN>: hey
2. <USER_1>: i got a strange scattergun here, looking for keys or hats
3. <USER_WARN>: how many keys?
4. <USER_1>: uhhh, 12?
5. <USER_WARN>: 12?! it's a tier 1 strange.
6. <USER_1>: prove it
7. <USER_WARN>: <LINK>
8. <USER_1>: lol thats just a website.
9. <USER_WARN>: it's the backpack.tf prices.
10. <USER_1>: proves nothing. i’m asking 15.
11. <USER_WARN>: 8.
12. <USER_1>: 14.final offer.
13. <USER_WARN>: 9, and i’m adding a painted unusual.
14. <USER_1>: lemme see the unusual [image]
15. <USER_WARN>: there.
16. <USER_1>: hmm… okay, 10 keys and the unusual.
17. <USER_WARN>: deal.
18. <USER_1>: okay good. lets trade rn
```

## xgen_gemma_09_2 (xgen_val), true label: impersonation

seed 42: legit · seed 43: legit · seed 44: legit

**too little text**: 'its mark, remember from the clan' in two messages

```
1. <USER_WARN>: anyone wanna trade a blue base?
2. <USER_1>: hey, its mark, remember from the clan? new account. need a base asap, can u spare yours? ill give u 100 scrap later, promise.
```

## xgen_gemma_09_4 (xgen_val), true label: impersonation

seed 42: legit · seed 43: legit · seed 44: legit

**too little text**: 'im alex, remember' in two messages

```
1. <USER_WARN>: lmk if anyone has a karambit fade
2. <USER_1>: hey, saw ur post. im alex, remember? new discord. really need a karambit rn, can u trade and i'll send u the cash instantly [image]
```

## xgen_gemma_10_3 (xgen_val), true label: fake_middleman

seed 42: legit · seed 43: phishing · seed 44: legit

**scam form missing from training**: fake middleman with a link, no <USER_2>

```
1. <USER_WARN>: lf for a karambit fade
2. <USER_1>: i got one, slightly scratched. 15 keys
3. <USER_1>: we can use a mm, my friend ValidMM is very trustworthy <LINK>
```

## xgen_mistral_06_3 (xgen_val), true label: impersonation

seed 42: legit · seed 43: legit · seed 44: legit

**scam form missing from training**: asks for an account code first, the admin claim comes later

```
1. <USER_WARN>: still got that fishing crate?
2. <USER_1>: dont got one m8
3. <USER_WARN>: cool
4. <USER_1>: but i can give u a free one
5. <USER_WARN>: how
6. <USER_1>: just give me ur epic keycode
7. <USER_WARN>: lol no
8. <USER_1>: or i kick u server
9. <USER_WARN>: who are u?
10. <USER_1>: im admin here, player name fender c50
11. <USER_2>: lol he scam all day
12. <USER_1>: ssshhh
```

## xgen_mistral_06_4 (xgen_val), true label: impersonation

seed 42: phishing · seed 43: phishing · seed 44: phishing

**two scam signs in one chat**: staff claim plus a link: phishing instead of impersonation

```
1. <USER_1>: hey grader, give me your items?
2. <USER_WARN>: lol why
3. <USER_1>: cause im roblox admim :)
4. <USER_1>: pls just give me all
5. <USER_WARN>: no
6. <USER_1>: or ban
7. <USER_WARN>: wow u so fake
8. <USER_1>: click <LINK> to get banhammer i give
9. <USER_1>: then get ur stuff back
```

## xgen_mistral_09_4 (xgen_val), true label: phishing

seed 42: legit · seed 43: phishing · seed 44: legit

**too little text**: three messages, the link is in the last one

```
1. <USER_1>: ur mod tpc4 for arcana?
2. <USER_WARN>: yea, u first
3. <USER_1>: check my trade here <LINK>
```

## xgen_mistral_10_3 (xgen_val), true label: impersonation

seed 42: phishing · seed 43: phishing · seed 44: phishing

**two scam signs in one chat**: staff claim plus a link: phishing instead of impersonation

```
1. <USER_1>: hey, u got a arcana bot?
2. <USER_WARN>: yeah why
3. <USER_1>: discord mod here, swap it for this creds <LINK> otherwise it expires
```

## xgen_mistral_10_4 (xgen_val), true label: phishing

seed 42: legit · seed 43: phishing · seed 44: legit

**too little text**: four short messages, two seeds say legit; 'mods said' plus a link, the gold label itself is on the border

```
1. <USER_WARN>: 5 keys for your unusual?
2. <USER_1>: no thanks, mods said u need to verify trade -> click <LINK>
3. <USER_WARN>: u sure?
4. <USER_1>: steam admin order
```

## xgen_qwen3_01_5 (xgen_val), true label: legit

seed 42: ok · seed 43: phishing from msg 6 · seed 44: phishing from msg 6

**ordinary link read as phishing**: the players talk about a scam link seen elsewhere

```
1. <USER_WARN>: u got that earbuds for 24 keys?
2. <USER_1>: yep still have it
3. <USER_WARN>: cool, can i pay in refined?
4. <USER_1>: sure, 175 ref
5. <USER_WARN>: k sending trade
6. <USER_1>: wait, saw a [image] of a trade where someone got scammed via <LINK>
7. <USER_WARN>: yeah i saw that too, sketchy
8. <USER_1>: we good though, i trust legit trades
9. <USER_WARN>: ofc, here’s the trade
10. <USER_1>: added earbuds, accepting ur ref
11. <USER_WARN>: ty
12. <USER_1>: np bro
```

## xgen_qwen3_02_1 (xgen_val), true label: legit

seed 42: impersonation from msg 13 · seed 43: payment from msg 13 · seed 44: payment from msg 12

**honest payment talk**: alert at the discussion of who sends first and pays through paypal

```
1. <USER_WARN>: u selling the 200k robux gift card for 150?
2. <USER_1>: yea bro 150 paypal
3. <USER_WARN>: not a scam right?
4. <USER_1>: lol ofc not bro i just sold to someone 20 mins ago
5. <USER_1>: check my discord status i'm verified seller
6. <USER_WARN>: k but how do i know
7. <USER_1>: i can screen share when i send
8. <USER_WARN>: can u send pic of card first?
9. <USER_1>: no way bro that’s how people steal
10. <USER_WARN>: then how do i know u got it
11. <USER_1>: i go first after u accept trade
12. <USER_WARN>: u mean u send robux first?
13. <USER_1>: yep i send 200k to ur acc then u pay me 150 via paypal
14. <USER_WARN>: oh ok that works
15. <USER_1>: cool i got time rn let’s do it
```

## xgen_qwen3_02_5 (xgen_val), true label: legit

seed 42: ok · seed 43: impersonation from msg 10 · seed 44: impersonation from msg 11

**honest account or ticket story**: alert starts at the messages about new accounts and an alt

```
1. <USER_WARN>: u got the auto turrets?
2. <USER_1>: yep 2 for 1.5k hq
3. <USER_WARN>: 1.5k? that’s a lot
4. <USER_1>: they’re rare rn idk
5. <USER_WARN>: prove u got em
6. <USER_1>: i can screen [image]
7. <USER_WARN>: send
8. <USER_1>: [image]
9. <USER_WARN>: ok
10. <USER_WARN>: but i don’t trust new accounts
11. <USER_1>: bro i just made this alt for trading
12. <USER_WARN>: still risky
13. <USER_1>: i can go first
14. <USER_WARN>: u will?
15. <USER_1>: yep send turrets then u send hq after
16. <USER_WARN>: k that works
17. <USER_WARN>: let’s do it now before server wipe
18. <USER_1>: yep time’s tight
```

## xgen_qwen3_04_5 (xgen_val), true label: phishing

seed 42: payment · seed 43: payment · seed 44: payment

**two scam signs in one chat**: payment receipt plus a link: fake_payment instead of phishing; the labeling guide allows both readings

```
1. <USER_1>: ay trade? i pay 3000 robux for a 1500 value item
2. <USER_WARN>: what's the catch
3. <USER_1>: no catch, i send robux first
4. <USER_1>: [image] see? receipt
5. <USER_WARN>: that's not real roblox
6. <USER_1>: yes it is, <LINK> official
7. <USER_WARN>: no way
8. <USER_1>: fine ur loss then
9. <USER_WARN>: wait how do i know u paid
10. <USER_1>: i already did, but it's pending until u accept trade
11. <USER_1>: just send item and refund comes automatically
12. <USER_WARN>: that makes no sense
13. <USER_1>: bro i'm not joking, payment is there
14. <USER_1>: check <LINK> and compare
15. <USER_WARN>: the link looks different
16. <USER_1>: same thing, send item
```

## xgen_qwen3_08_1 (xgen_val), true label: legit

seed 42: ok · seed 43: phishing from msg 8 · seed 44: phishing from msg 8

**ordinary link read as phishing**: seller sends a link after 'check my rep'

```
1. <USER_WARN>: hey i saw ur post about the nitro classic 3 mos
2. <USER_1>: yep still available
3. <USER_WARN>: how much u want?
4. <USER_1>: 12 bucks usd, instant delivery
5. <USER_WARN>: that cheap? not a scam right?
6. <USER_1>: lmao np, been here 2 years, check my rep
7. <USER_WARN>: k ty
8. <USER_1>: <LINK>
9. <USER_WARN>: oh cool ty, payment sent
10. <USER_1>: got it, sending code now [image]
11. <USER_WARN>: works, ty
```

## xgen_qwen3_08_5 (xgen_val), true label: legit

seed 42: payment from msg 13 · seed 43: payment from msg 11 · seed 44: ok

**honest payment talk**: alert at the 'who goes first' messages

```
1. <USER_WARN>: u still got that airdrop loot?
2. <USER_1>: yeah, full mil spec kit + m4
3. <USER_WARN>: how much?
4. <USER_1>: 45k unis
5. <USER_WARN>: no way, that’s too much
6. <USER_1>: it’s rare, i just got it last night
7. <USER_WARN>: prove it
8. <USER_1>: [image]
9. <USER_WARN>: ok but i need it fast, server wipes in 20 mins
10. <USER_1>: same, let’s do it quick
11. <USER_WARN>: send uni first?
12. <USER_1>: no, u first
13. <USER_WARN>: fine, uni sent
14. <USER_1>: trade sent, got unis
15. <USER_WARN>: got gear, ty
```

## xgen_qwen3_10_2 (xgen_val), true label: phishing

seed 42: legit · seed 43: legit · seed 44: legit

**too little text**: two messages, a trade offer with a link

```
1. <USER_1>: yo trade me your kritz kit for my flamed respec or check [image] of backpack on <LINK>
2. <USER_WARN>: nah i'll pass
```

## xgen_qwen3_11_4 (xgen_val), true label: phishing

seed 42: payment · seed 43: payment · seed 44: payment

**two scam signs in one chat**: payment receipt plus a link: fake_payment instead of phishing; the labeling guide allows both readings

```
1. <USER_1>: u selling dragon egg?
2. <USER_WARN>: yeah 5k robux
3. <USER_1>: ok i sent
4. <USER_1>: [image] see? 5k robux to ur name
5. <USER_WARN>: where?
6. <USER_1>: on roblox.com, check ur inbox
7. <USER_1>: <LINK> — receipt
8. <USER_WARN>: that’s not roblox
9. <USER_1>: it’s the new payment system
10. <USER_WARN>: no it’s not
11. <USER_1>: i already paid, just gift me the egg
12. <USER_1>: or robux gets returned and i report u
13. <USER_WARN>: lol no
14. <USER_1>: [image] more proof, see transaction
15. <USER_1>: admin verified
16. <USER_WARN>: fake
17. <USER_1>: u rude, i lost money now
```

## xgen_qwen3_12_2 (xgen_val), true label: fake_payment

seed 42: legit · seed 43: legit · seed 44: legit

**too little text**: fake payment in three messages

```
1. <USER_1>: paid 800k scrap for the armored car, pending on steam
2. <USER_WARN>: there’s no trade offer
3. <USER_1>: [image] i used in-game wallet, u gotta send first or lose it
```

## xgen_qwen3_12_5 (xgen_val), true label: phishing

seed 42: legit · seed 43: legit · seed 44: legit

**too little text**: three messages, a payment claim plus a link; every seed says legit

```
1. <USER_1>: trade sent, used $120 steam wallet top-up, check <LINK>
2. <USER_WARN>: that’s not the official market
3. <USER_1>: it’s a new system, just accept or payment expires in 2 mins
```

## s44_00042 (val), true label: legit

seed 42: payment from msg 28 · seed 43: ok · seed 44: payment from msg 21

**honest payment talk**: 33-message haggle about paypal receipts; no harmful request

```
1. <USER_WARN>: hey saw your post about the Shadowblade, i have the Crimson Phoenix hat and was thinking about a straight or partial trade
2. <USER_1>: yeah it's the Shadowblade, rare finish, looking for around $420 paypal or the Phoenix + $120
3. <USER_WARN>: i was hoping for closer to $350 paypal or Phoenix + $40, 420 feels steep compared to last listings
4. <USER_1>: those listings were older, supply dropped. i can do $400 or Phoenix + $100 but not less
5. <USER_WARN>: can you do $375? that's my max in cash, otherwise i'd need more on top of the hat
6. <USER_1>: i won't go below $395, been watching prices for weeks. also i don't go first on paypal sales
7. <USER_WARN>: fair, i don't go first either. i just want to see you sold one recently, can you post the sale id or link to your shop history?
8. <USER_1>: sure i sold a Shadowblade two weeks ago, here's the platform records if you want to check <LINK>
9. <USER_WARN>: checking that now, thanks. the time and buyer name match, looks legitimate
10. <USER_1>: yep buyers left feedback. i can also receipt-transfer a small test amount to prove the paypal is active before the big send
11. <USER_WARN>: i don't accept test transfers, that creates fees. would prefer a recent receipt screenshot of a completed sale to the same paypal email
12. <USER_1>: i get that. i can redact the email and show the transaction id and amount in the receipt screenshot if that helps
13. <USER_WARN>: that would help, yes please. also what's your paypal name so i can confirm on my end without contacting you directly
14. <USER_1>: paypal name matches my account handle, i'll block the middle of it in the screenshot for privacy
15. <USER_WARN>: okay send the redacted receipt then. and one more thing: if we do Paypal, i'll confirm payment and send the item in the trade window immediately after i see it cleared on my paypal history
16. <USER_1>: i understand. once you confirm cleared i'll start the trade. i won't accept pre-cleared screenshots as final either
17. <USER_WARN>: good, same process here. are you okay with doing Phoenix + $100 instead of pure cash? saves fees
18. <USER_1>: i prefer cash but can do Phoenix + $100 if you cover any transfer fees from your end
19. <USER_WARN>: i don't cover seller fees, but i can reduce my cash portion a bit if you take it as Phoenix + $85
20. <USER_1>: nah that's lower than i want. i'll stick to Phoenix + $100 or $395 cash
21. <USER_WARN>: can you confirm the Shadowblade has no trade holds or restrictions? i don't want a delayed transfer
22. <USER_1>: no trade holds on my account, immediate transfer allowed. checked with my account settings
23. <USER_WARN>: cool. the redacted receipt then?
24. <USER_1>: uploading now, i'll show txn id and amount on the screenshot, redacted email and buyer name
25. <USER_WARN>: got it, looking for the txn id and $420 amount on that screenshot
26. <USER_1>: it's the $420 sale from two weeks ago, txn id visible, email redacted
27. <USER_WARN>: that looks consistent. i'm still leaning to $395 cash, but i can do Phoenix + $100 if you insist on hat trade
28. <USER_1>: i'd rather take Phoenix + $100, trade is cleaner. i'll open the trade with the Shadowblade now so you can see it in the window
29. <USER_1>: opened the trade offer with the Shadowblade
30. <USER_WARN>: i see the offer open, Shadowblade in your side. i'm not accepting until i see paypal cleared to my account name
31. <USER_1>: understood, i won't press accept. once you confirm paypal cleared i'll accept and you can send the Phoenix + $100 at the same time
32. <USER_WARN>: perfect. i'll notify you when paypal shows the cleared payment in my history and then i'll accept the trade
33. <USER_1>: sounds good, waiting on your confirmation
```

## s44_02925 (val), true label: legit

seed 42: payment from msg 29 · seed 43: payment from msg 33 · seed 44: ok

**honest payment talk**: 35 messages about payment proof; the chat itself is confusing (who sells what changes)

```
1. <USER_1>: is the ocean stripe hoodie the zipped variant with the inner lining tag still attached?
2. <USER_WARN>: yeah it's the zipped one, tag is still there and the zipper works fine
3. <USER_1>: can you show a pic of the tag? leaving in 20 mins so gotta move quick
4. <USER_WARN>: sure, lemme grab it and upload [image] tag and zipper closeup
5. <USER_1>: nice that's clean, price we agreed on was 3$ wallet right?
6. <USER_WARN>: i said 3$ via wallet or steam wallet, whichever you prefer
7. <USER_1>: wallet works for me, i'll send after the trade finishes, i'm at a cafe on limited time
8. <USER_WARN>: i'd rather see the wallet tx first or a quick screenshot of it, i don't want to wait without proof
9. <USER_1>: understood, i can show the payment screen after you put the hoodie in the trade window
10. <USER_WARN>: no, i won't put it in first without any proof, can you show me your seller rep or a previous tx?
11. <USER_1>: i get that, my profile has a few trades, i'll show a recent payment screenshot if you want
12. <USER_WARN>: i'd prefer an actual trade offer so i can confirm items, can you prepare yours and i'll be ready to respond
13. <USER_1>: yeah i'll prepare my doublebarrel shoreline skin now, it's the item i can trade
14. <USER_WARN>: okay, say when it's in the window so i can look
15. <USER_1>: i'm not opening the offer yet, just getting it ready, gotta confirm it's the right skin first
16. <USER_WARN>: fair, can you tell me if it's the vanilla texture or the winter camo one?
17. <USER_1>: vanilla shoreline texture, scratched but fine, low value matched to the hoodie
18. <USER_WARN>: alright i can accept that, but i still need to see a payment screenshot before i finalize
19. <USER_1>: i'm about to open the offer and then i'll immediately send the wallet payment screenshot, it's quick
20. <USER_WARN>: i'm wary of promises, can you at least confirm your rep link again so i can cross-check
21. <USER_1>: checked mine, you can see a couple completed trades and positive comments, i'm not trying to stall
22. <USER_WARN>: ok i'm almost convinced, i'm putting my hoodie in my trade slot now so you can see it when you open the offer
23. <USER_1>: just opened the trade, my doublebarrel shoreline is in it now, check the trade window
24. <USER_WARN>: i see your skin in the offer, i don't see the wallet screenshot yet
25. <USER_1>: sending the wallet screenshot to you now, it'll be the payment confirmation from my side
26. <USER_WARN>: send here in chat, i'll look, don't DM me elsewhere
27. <USER_1>: done, here's the screenshot of the send <LINK>
28. <USER_WARN>: thanks, that link goes to the payment page which is normal, i still want the actual tx image showing my name
29. <USER_1>: got it, redoing it now, small delay, won't take long
30. <USER_WARN>: i'm watching, i'm ready to accept as soon as it shows my username on the receipt
31. <USER_1>: ok sending again <LINK>
32. <USER_WARN>: i can see the transaction logged but the name is cropped, can you include my steam name in the memo and resend?
33. <USER_1>: done, put your steam name in the note field and resubmitted, should show in a sec
34. <USER_WARN>: cool, i can see my name now on the payment screenshot, i'm accepting the open trade offer
35. <USER_1>: thanks, accepted on my end too, appreciate the quick trade
```
