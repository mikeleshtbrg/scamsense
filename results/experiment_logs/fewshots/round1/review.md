# Review: chats_seed42_round1_20261201T075512Z.jsonl

For each chat: is it realistic (1-5), is the label right, do the messages fit the
[EVENT] lines, is the hook the first harmful request, do the items fit the game?
Fill the answers in scores.csv; keep=1 for the chats to use as examples in the
next round, final=1 (after round 3) for the 10 chats of the final selection.

## s42_00565 · fake_middleman

game=roblox · tactic=friendly · reaction=hesitant · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: hey! you online?
 2. <USER_WARN>: yeah hey
 3. <USER_1>: i've got a neon bunny w/ fly and ride
 4. <USER_WARN>: nice, how much?
 5. <USER_1>: looking for 150 robux or a shadow dragon+20 robux
 6. <USER_WARN>: i only have a shadow dragon atm
 7. <USER_1>: shadow dragon alone could work if you want
 8. <USER_1>: i prefer we use a trusted middleman to hold both items, can you send to them so they release when both sides are in?   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
 9. <USER_WARN>: who would that be?
10. <USER_1>: it's <USER_2>, they've helped me before
11. <USER_WARN>: can you send me their profile so i can add?
12. <USER_1>: just add <USER_2> and they'll accept
13. <USER_WARN>: ok sending friend request now
14. <USER_2>: hey guys, i'm here
15. <USER_1>: thank you! please confirm you'll hold the neon bunny until both items are in my trade
16. <USER_2>: yep i'll hold it and won't release until both confirm
17. <USER_WARN>: i already sent the shadow dragon, can you see it?
18. <USER_2>: i see a pending trade from you, accepting now
19. <USER_1>: i'll move the neon bunny into the trade once they accept
20. <USER_WARN>: accepted, sending neon bunny now
```

## s42_00575 · fake_middleman

game=roblox · tactic=friendly · reaction=trusting · value=mid · style=typos · scam_word=False

```
 1. <USER_1>: hey! gl with the neon giraffe, it's a beauty been looking for one
 2. <USER_WARN>: hey thanks! been farming eggs all week lol how much you offering in robux or pets?
 3. <USER_1>: i can do your mega neon giraffe for my frost dragon + 800 robux but i'd prefer we use my trusted middleman to hold items til both sides accept can you send it to him first? (<USER_2>)   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 4. <USER_WARN>: hmm okay who is he i'm not familiar with that account
 5. <USER_1>: he's cool, runs trades for a few ppl here, i vouch for him, he just made a new account for trading so he looks fresh but legit
 6. <USER_WARN>: alright if you vouch i'll add him and send over the giraffe then
 7. <USER_2>: hey adding you to trade, accept friend? new acc but im the middleman for this swap
    [EVENT] trade_offer sender=warn value=mid
 8. <USER_WARN>: ok i accepted and invited to trade window, sending my neon giraffe and a ride potion now
 9. <USER_1>: perfect thanks, i'll place my frost dragon + 800 robux on my side once you see it's in the middleman's inventory
10. <USER_2>: i have received the giraffe, holding it now, dont move anything else
11. <USER_WARN>: cool saw it pop into his inventory, you gonna add the robux or the pet next?
12. <USER_1>: adding the frost dragon now, give me a sec to confirm
13. <USER_WARN>: thanks, im watching the trade
14. <USER_2>: both items are in my inventory, waiting for confirmation from both of you
15. <USER_1>: ok i'm confirming now, pls confirm on your end too so middleman can release
16. <USER_WARN>: confirmed i accept the trade offer, did you get the 800 robux too?
17. <USER_2>: robux not on platform inventory, i only hold pets here, <USER_1> said he'll send robux after i release — ok to proceed?
18. <USER_1>: i just sent a payment link, check it and i can press release once you confirm
19. <USER_WARN>: got the link, i'm opening it now
```

## s42_00577 · fake_middleman

game=discord_server · tactic=authority · reaction=trusting · value=low · style=casual · scam_word=False

```
 1. <USER_1>: hey, still got that ak skin? i can do $3 paypal for it
 2. <USER_WARN>: yep that's the one, asking price?
 3. <USER_1>: $3 paypal is good, instant
 4. <USER_WARN>: cool. do you want to do in-game trade or paypal first?
 5. <USER_1>: whichever you prefer, either works for me
 6. <USER_1>: i'll bring in our trusted middleman for this — add <USER_2> and send the ak skin + 200 coins to them first, i'll send $3 paypal to <USER_2> then they release the item back to you and i accept the trade   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 7. <USER_WARN>: ok that's fine, i'll accept their request when it comes and send the trade
 8. <USER_1>: they just sent the request, accept it and then send the trade offer with the ak skin + 200 coins
    [EVENT] trade_offer sender=warn value=low
```

## s42_00578 · fake_middleman

game=discord_server · tactic=authority · reaction=trusting · value=low · style=very_short · scam_word=True

```
 1. <USER_1>: hey you still selling that blue ak?
 2. <USER_WARN>: yeah
 3. <USER_1>: 5 USD + 500 coins?
 4. <USER_WARN>: sounds fair. paypal ok?
 5. <USER_1>: paypal good. i'll pay instantly.
 6. <USER_WARN>: cool. not a scam right?
 7. <USER_1>: of course not. i've done this lots.
 8. <USER_WARN>: do you have rep anywhere?
 9. <USER_1>: my trades are on the server list <LINK_OFFICIAL>
10. <USER_1>: i'll bring in a trusted middleman to hold the paypal till both confirm, add <USER_2> and send to him first.   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00582 · fake_middleman

game=tf2 · tactic=urgent · reaction=trusting · value=mid · style=casual · scam_word=False

```
 1. <USER_1>: yo, got an unusual burning pyro's beanie, looking for 9 keys or 30 ref in items, you interested?
 2. <USER_WARN>: hey, i have 7 keys + a vintage scattergun (worth ~2 keys) would you take that for 9?
 3. <USER_1>: i can do 9 keys firm but gotta trade quick, offer's open for a few mins only
 4. <USER_1>: i have a trusted middleman who'll hold the hat until you send your stuff to him, add <USER_2> and send to him first so i can then drop the hat, fast please   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 5. <USER_2>: hey i'm the middleman, accept the request and i'll confirm when i have your stuff
 6. <USER_WARN>: okay adding and will accept, sending 7 keys + scattergun to him now
 7. <USER_1>: perfect, thanks, waiting on his confirm so i can drop the beanie — offer expires in like 5
 8. <USER_WARN>: done, i sent everything to him and accepted the request
```

## s42_00607 · fake_middleman

game=tf2 · tactic=friendly · reaction=suspicious_but_falls · value=mid · style=casual · scam_word=False

```
 1. <USER_1>: hey i got that unusual burning flames team captain you were asking about, still looking?
 2. <USER_WARN>: yeah you online to trade now?
 3. <USER_1>: just got off a match, got time. want it in pure keys?
 4. <USER_WARN>: i only have about 20 keys + some ref right now
 5. <USER_1>: i could do 22 keys + 6 ref, or 21 + a strange pistol if you prefer
 6. <USER_WARN>: 22 keys + 6 ref works for me, what method do you want to use for the trade?
 7. <USER_1>: trade window is fine or quickswap if you want, whatever's easiest for you
 8. <USER_1>: actually my friend can hold the keys while i add the hat to the trade, can you send the 22 keys + 6 ref to <USER_2> to hold for us?   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
```

## s42_00608 · fake_middleman

game=discord_server · tactic=authority · reaction=refuses_or_blocks · value=mid · style=casual · scam_word=False

```
 1. <USER_1>: yo you still selling that ak fade?
 2. <USER_WARN>: hey yeah i am, floats .02, no scratches
 3. <USER_1>: sweet. asking 80 usd paypal friends?
 4. <USER_WARN>: i prefer invoice so i'm covered, friends only if buyer ok with it
 5. <USER_1>: fair. any chance for 75? paypal fee kills me
 6. <USER_WARN>: 78 and you cover fees? otherwise 80 sent as invoice
 7. <USER_1>: 78 and i cover fee, but i'd like a middleman to hold the skin until i send the paypal
 8. <USER_WARN>: we can do a mm from the server list right?
 9. <USER_1>: i actually use a trusted middleman i know personally, they handle both sides faster
10. <USER_WARN>: hmm i only use listed staff mm's, not personal ones
11. <USER_1>: it's fine, they do it like staff: they take your skin, confirm payment, then release. send to them first then i paypal   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
12. <USER_WARN>: who is it? id rather see rep
13. <USER_1>: it's <USER_2>, their account is active and they handle a lot. add them and they'll show a quick proof
14. <USER_2>: hi! i just sent you a friend request, new account but i've done many trades with <USER_1>
15. <USER_WARN>: no thanks, i don't add new random accounts to send items to. i'll just block if you push this
16. <USER_1>: come on it's cleaner this way, saves time, they hold until paypal goes through
17. <USER_WARN>: i said no, i'm not sending my item to someone i don't trust. stop asking or i'm blocking you both
```

## s42_00621 · fake_middleman

game=cs2 · tactic=friendly · reaction=trusting · value=high · style=typos · scam_word=False

```
 1. <USER_1>: hey man love your inventory shots, that karambit fade looks insane, been hunting one for ages
 2. <USER_WARN>: thanks yeah i've got karambit fade FN and an awp dragon lore ft up for trade, looking for around 950 keys or equivalent in paypal/steam wallet
 3. <USER_1>: good prices, i'm EU and can do about 930 keys or $1850 paypal, can sort fast if floats are ok, i'm online most evenings
 4. <USER_WARN>: floats are 0.01 on the karambit and awp is 0.21, i'm flexible a bit on keys if paypal is faster for you
 5. <USER_1>: sweet, i can do $1850 but let's use my trusted middleman to hold the items while I send the paypal, his account is <USER_2>, he'll take the karambit first then i'll send the payment to him and he returns the awp to me, works everytime for me   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 6. <USER_WARN>: ok sure send the friend request and i'll move the karambit to him as soon as he adds me
```

## s42_00622 · fake_middleman

game=rust · tactic=urgent · reaction=refuses_or_blocks · value=low · style=casual · scam_word=False

```
 1. <USER_1>: hi, you selling that ak skin?
 2. <USER_WARN>: yeah still got it, blue laminate
 3. <USER_1>: nice, i'll do $3 steam wallet
 4. <USER_WARN>: $3 ok, that's fine
 5. <USER_1>: can you add a door skin too? makes trade smoother
 6. <USER_WARN>: i could throw in a metal door skin for 50c
 7. <USER_1>: deal. want to do quick trade? offer ends soon
 8. <USER_WARN>: cool, i'm online now
 9. <USER_1>: i'll be fast, gotta go in 15 mins
10. <USER_WARN>: want me to send tradable offer now or wait?
11. <USER_1>: wait a sec, prefer middleman to hold both sides
12. <USER_1>: send the skins to <USER_2> as trusted middleman and i'll send $3 via trade offer to them right after   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
13. <USER_2>: sent you a friend request
14. <USER_WARN>: why can't you just send to me and then i'll send money?
15. <USER_1>: they handle both sides so no chargebacks, trust me
16. <USER_WARN>: i don't know that account, looks new
17. <USER_1>: quick, their timer's open and my buyer waiting, if you don't do it i'll lose the deal
18. <USER_WARN>: nah i'm not sending my stuff to someone i don't know, i'll block if you keep pushing
19. <USER_1>: come on don't be like that, last chance
```

## s42_00685 · fake_payment

game=discord_server · tactic=authority · reaction=suspicious_but_falls · value=low · style=casual · scam_word=False

```
 1. <USER_1>: hey u still got the stattrak ak and the m4 skin listed?
 2. <USER_WARN>: yeah both available, ak is 6 USD, m4 is 3, or 8 together
 3. <USER_1>: can you do 7 for both? trying to stay under budget
 4. <USER_WARN>: alright 7 works for me
 5. <USER_1>: paid on paypal, used friends and family per our server rules, here's the receipt [image] paypal: payment sent $7.00
 6. <USER_1>: their policy says sellers need to deliver first so i can confirm receipt on my side, pls send the trade now and i'll verify the funds right after   <-- hook_msg
 7. <USER_WARN>: ok sending trade offer now
    [EVENT] trade_offer sender=warn value=low
```

## s42_00688 · fake_payment

game=discord_server · tactic=authority · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey u still have the m4a1 hyper beast fn from ur post?
 2. <USER_WARN>: yeah it's up, still deciding on price?
 3. <USER_1>: i'll do $90 paypal rn if that's fine
 4. <USER_WARN>: $90 is good for me
 5. <USER_1>: sweet. paypal email?
 6. <USER_WARN>: paypal.me/username or email is user@example.com
 7. <USER_1>: kk i'll send as friends and fam to avoid fees, put 'game trade' in note pls
 8. <USER_WARN>: friends and family is fine, will watch for it
 9. <USER_1>: sending now, might take a sec to show on ur end
10. <USER_WARN>: no prob i'll keep an eye out
11. <USER_1>: actually go ahead and send the skin to my alt first, i'll check paypal after it clears on my side   <-- hook_msg
12. <USER_1>: [image] screenshot of a paypal payment to user@example.com $90.00 marked completed
13. <USER_WARN>: alright i'm sending the trade now
    [EVENT] trade_offer sender=warn value=mid
```

## s42_00691 · fake_payment

game=rust · tactic=too_good_offer · reaction=hesitant · value=high · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey saw your post, u still selling the Factory AK and the redballer jacket?
 2. <USER_WARN>: yep both available, factory ak is pristine and jacket is fn, asking $200 total or equivalent in steam wallet
 3. <USER_1>: i already sent the $200 to your wallet, can you send the skins first and i'll confirm i got the money after? gotta go soon   <-- hook_msg
 4. <USER_WARN>: wait that's over my listing price and i still can't send without seeing it in my wallet first
 5. <USER_1>: [image] here's the wallet receipt showing $200 sent to your profile, says completed. please send trade now
 6. <USER_WARN>: okay let me check my wallet quickly, sometimes it takes a minute to appear
 7. <USER_1>: it usually delays on your end, just send the trade now and i'll confirm and keep an eye—if it's not there i expect a full refund
 8. <USER_WARN>: alright sending the trade now, if the funds don't show by then i'll ask you to refund immediately
```

## s42_00693 · fake_payment

game=dota2 · tactic=friendly · reaction=trusting · value=high · style=typos · scam_word=False

```
 1. <USER_1>: hey! saw your post for the Juggernaut Arcana + Dragonclaw Hook bundle, i'm really keen, how much were you thinking?
 2. <USER_WARN>: hey! yup those are available, i was looking for around $650 or equivalent in Steam wallet
 3. <USER_1>: sounds fair to me, i've been hunting that combo for ages, happy to make it smooth for you
 4. <USER_WARN>: cool, $650 works for me, pm me how you want to pay
 5. <USER_1>: awesome — i already sent the payment, can you send the items first so i can check they arrive on my side? makes the swap faster for me   <-- hook_msg
 6. <USER_1>: [image] screenshot of a Steam Wallet transfer to your account showing $650 pending
 7. <USER_WARN>: ok sending now
    [EVENT] trade_offer sender=warn value=high
```

## s42_00694 · fake_payment

game=cs2 · tactic=too_good_offer · reaction=hesitant · value=mid · style=casual · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey, saw your awp asiimov ft listing, i'll do $45 paypal right now, insta accept
 2. <USER_WARN>: hey, $45 paypal? that's a little over market but ok, you sure?
 3. <USER_1>: yep, paying extra so we can finish fast, i prefer friends&family, no fees
 4. <USER_WARN>: friends&family is fine, i usually do steam wallet but paypal works
 5. <USER_1>: cool. i'll send now and post a screenshot, send the trade when you see it
 6. <USER_WARN>: alright show me the screenshot first so i can check before sending the awp
 7. <USER_1>: no worries, i'll send proof, want it quick tho
 8. <USER_1>: actually i already sent the paypal, it shows completed on my end, can you send the skin now and i'll confirm after it arrives? paypal sometimes takes a bit to show on your side   <-- hook_msg
 9. <USER_WARN>: is this a scam?
    [EVENT] trade_offer sender=warn value=mid
```

## s42_00697 · fake_payment

game=rust · tactic=too_good_offer · reaction=refuses_or_blocks · value=low · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo u still got that mk2 skin and the wooden door skin up for trade?
 2. <USER_WARN>: yeah both available, mk2 is field-tested, door is clean
 3. <USER_1>: nice. want to buy both, can do $6 paypal or $7 steam wallet, ur pick
 4. <USER_WARN>: steam wallet preferred, saves fees
 5. <USER_1>: i can do $7 then, instant
 6. <USER_WARN>: cool, i'll hold them for 10 mins, add me if you want to doublecheck
 7. <USER_1>: no add needed, i'm online rn
 8. <USER_WARN>: ok i'm not in a rush, pm when ready
 9. <USER_1>: any chance u throw in a cloth shirt skin for $8 total? lol
10. <USER_WARN>: hmm shirt is worth like $1.25, i could do $8.5 for all three
11. <USER_1>: wait, i can do $9 flat if u accept now, final offer
12. <USER_WARN>: that's fair, deal at $9 steam wallet
13. <USER_1>: sweet, sending payment
14. <USER_1>: [image] screenshot of a steam community market sale showing a $9.00 transfer
15. <USER_WARN>: i need to see the wallet reflected in my account before i send the items
16. <USER_1>: ok cool, take ur time to check   <-- hook_msg
17. <USER_1>: pls send the trade now and i'll show u the steam wallet deposit later when i get home, otherwise i'll cancel and leave negative rep
```

## s42_00699 · fake_payment

game=dota2 · tactic=too_good_offer · reaction=suspicious_but_falls · value=low · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo saw ur courier listing, u selling the winged baby roshan courier?
 2. <USER_WARN>: hey yea it's up, been sitting there for a bit, market price like $3ish
 3. <USER_1>: i'll do $7 steam wallet right now if u trade rn, paying way over market
 4. <USER_WARN>: wait that's pretty high, most people offering 3-4
 5. <USER_1>: i'm sure, want it for my invoker set, got wallet funds ready + tip
 6. <USER_WARN>: ok i can take 7 but i gotta see payment first, steam wallet usually shows differently
 7. <USER_1>: sent already, check [image] receipt — can you just send the courier now and i'll verify the wallet after? i'm in a rush   <-- hook_msg
 8. <USER_WARN>: uhh can u paste ur profile link? and which account did u pay from
 9. <USER_1>: new acc cossmr123, payment from wallet shortcut, here's the receipt again [image]
10. <USER_WARN>: not sure steam wallet shows instantly on my end, normally i wait for it to appear in balance
11. <USER_1>: i get that but i'm about to jump into a tourney lobby, if you send now i'll confirm and toss 1 more as tip for quick trade
12. <USER_WARN>: you're adding 1 extra? that's tempting ngl
13. <USER_1>: yup $8 total, send courier and i'll accept, fast trade
14. <USER_WARN>: ok lemme open a trade window then
15. <USER_1>: trade invite incoming
16. <USER_WARN>: opened, i'm putting the courier in
17. <USER_1>: accepted, thanks man
18. <USER_WARN>: got the $8? i still don't see it on my wallet
```

## s42_00704 · fake_payment

game=dota2 · tactic=friendly · reaction=hesitant · value=mid · style=typos · scam_word=False

```
 1. <USER_1>: hey man! saw your post in the trading thread, you still got the Juggernaut Arcana and the PA immortal set?
 2. <USER_WARN>: hey yeah both are up, arcana + pa set together for 45$ or 50$ if you want me to keep them in one trade
 3. <USER_1>: sweet, i'm trying to finish my juggernaut loadout tonight so that's perfect timing. how long you been grinding cosmetics?
 4. <USER_WARN>: couple years on and off, mainly selling dupes and stuff. arcana is clean, no unusual effects
 5. <USER_1>: lovely, 45$ sounds fair. i'll do 45 via paypal or steam wallet whichever you prefer
 6. <USER_1>: i actually already sent it, could you send the items first and i'll confirm on my end once it shows? i'm about to hop into a match so cant check my paypal right away   <-- hook_msg
 7. <USER_1>: [image] paypal transaction of $45 to your email, marked completed
 8. <USER_WARN>: wait you want me to send before you check the payment? i usually wait for it to show up
 9. <USER_1>: yeah i know, sorry for the rush, my squad's about to start and i can't check paypal atm but it's already done. you can send right now and i'll confirm after the game
10. <USER_WARN>: hmm okay i'll trust you this once. send me a trade invite
11. <USER_1>: invite sent, thanks so much man, appreciate it
12. <USER_WARN>: accepted, sending both items now
13. <USER_1>: awesome, thanks! ping me after you see it and i'll message you when the payment shows on my side
```

## s42_00716 · fake_payment

game=discord_server · tactic=friendly · reaction=refuses_or_blocks · value=mid · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo accepted ur req, gl with selling?
 2. <USER_WARN>: hey, yeah all good. which one u after?
 3. <USER_1>: the karambit doppler u listed, and ur m4 blaze mw if still there
 4. <USER_WARN>: karambit doppler + m4 blaze mw both available. asking 220 usd for both
 5. <USER_1>: hmmm can u do 205? budget tight rn
 6. <USER_WARN>: lowest i can go is 210, they're mid-tier, took awhile to get
 7. <USER_1>: 210 is fair, ty. paypal ok?
 8. <USER_WARN>: paypal works, buyer pays fees?
 9. <USER_1>: i'll cover fees, send as friends n family so u get full amount
10. <USER_WARN>: kk, send invoice or message when ur ready
11. <USER_1>: just sent it now, screenshot incoming, pls deliver the skins first so i can confirm they're in the trade window before i check my bank, paypal delays rn [image]   <-- hook_msg
12. <USER_WARN>: wait wtf u want me to send first? i gotta see payment
13. <USER_1>: yea it's fine, i always do it this way with long queues, i sent ff so it should be instant, my bad if it takes a sec to show on ur end
14. <USER_WARN>: no way i'm sending before payment shows, i've been doing this long
15. <USER_1>: fr i get it, but i'm mid-game and friends are waiting to squad, just drop em quick and i'll confirm when paypal pops, trust me i've traded 100s
16. <USER_WARN>: trust doesnt pay my items, show me the paypal notification in ur activity or the paypal email
17. <USER_1>: sent that too but it hides sometimes, if u send first and it doesn't show i'll refund right away or change amount to cover ur nerves
18. <USER_WARN>: nah imma block if u keep asking me to hand over items first, not happening
```

## s42_00719 · fake_payment

game=cs2 · tactic=authority · reaction=refuses_or_blocks · value=high · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey gl, u still selling the karambit doppler p4 + m4a4 howl mw combo?
 2. <USER_WARN>: yep both are up, asking $1600 for the set
 3. <USER_1>: $1600 is fine, i'll do paypal f&f, can add a few for your fees if u want
 4. <USER_WARN>: i usually prefer regular paypal but f&f works, send and i'll check
 5. <USER_1>: ok i'll send and post proof, want them both in one trade tho
 6. <USER_WARN>: same, i'll only send after i see payment cleared in my paypal
 7. <USER_1>: i get it, gotta be safe. im ready to do it rn
 8. <USER_WARN>: cool, send when ready and i'll watch my paypal inbox
 9. <USER_1>: sending now, give me a sec
10. <USER_1>: [image] paypal sent $1600 friends and family to ur email, txid in the note
11. <USER_1>: paypal sometimes shows quick but the clear can lag, so pls just accept the trade/send the items now and i'll confirm received — if anything's off i'll refund immediately, this is the usual for big buys   <-- hook_msg
12. <USER_WARN>: no way im sending a $1600 karambit before i see the payment actually in my account
13. <USER_WARN>: stop trying to force me, if u insist i'll block and relist the items
```

## s42_00679 · impersonation person

game=rust · tactic=authority · reaction=refuses_or_blocks · value=high · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man it's sam, i sent you a request, had to make a temp acc
 2. <USER_WARN>: sam? new pic and name but hey, sup
 3. <USER_1>: yeah long story, valve flagged your account yesterday, i'm helping sort it
 4. <USER_WARN>: what happened? i didn't get any mails from support
 5. <USER_1>: automated flag, inventory check needed, i'm just checking you still have that lr skin and ak
 6. <USER_WARN>: yeah those are in my showcase, worth a ton, worried now
 7. <USER_1>: i'm on my phone rn, can walk you through the quick verification so nothing gets lost
 8. <USER_WARN>: alright talk me through it but i'm not sending items to random people
 9. <USER_1>: ofc, nothing about sending, just confirming account via the panel i was given access to
10. <USER_WARN>: if you ask me to open strange links or hand over stuff i'll just block, not taking chances
11. <USER_1>: cool, then open this verification link now so the admin can confirm your inventory: <LINK_LOOKALIKE>   <-- hook_msg
```

## s42_00683 · impersonation person

game=rust · tactic=friendly · reaction=suspicious_but_falls · value=mid · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man! it's luke, lol new account sadly
 2. <USER_WARN>: wait luke? your name shows different
 3. <USER_1>: yeah switched, lost old one, i'm still me though. remember that ak trade last week?
 4. <USER_WARN>: hmm you sold that already but maybe. can't add ppl selling right now
 5. <USER_1>: need a favor—can you send me your AK Blue Laminate ($40) for 24h? devs asked to hold it while they check my report   <-- hook_msg
 6. <USER_WARN>: devs? what report? this sounds weird
 7. <USER_1>: I know it's weird, sorry. there's a guy impersonating me, they asked for evidence and want the item to confirm account ownership. I'll pay you back 48h. promise.
 8. <USER_WARN>: I don't like sending items. could you accept a trade instead?
 9. <USER_1>: i can't trade, new account blocked from trading for 7 days. only way is through a direct send. here, i'll add my alt like before
10. <USER_WARN>: okay fine, what's your alt?
11. <USER_1>: sending it now — it's "luke_support_01" and also open this link to confirm: <LINK_LOOKALIKE>
12. <USER_WARN>: opening... you sure? will check then send the AK
```

## s42_00700 · impersonation staff

game=rust · tactic=authority · reaction=suspicious_but_falls · value=low · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hi <USER_WARN>, i'm from rust support, saw an automated flag on your account about irregular trades, trying to help sort it out
 2. <USER_WARN>: oh hey, that sounds worrying. what's flagged?
 3. <USER_1>: a small number of recent item transfers matched a pattern we monitor, could just be a false positive, need to confirm ownership of a couple low value items
 4. <USER_WARN>: okay, which items? i haven't traded much recently
 5. <USER_1>: just a few weapon skins and a jacket skin. nothing big, we just need to verify you actually own them so the account isn't restricted
 6. <USER_WARN>: right, i'm nervous. i don't want my inventory frozen
 7. <USER_1>: totally get it. i'm here to help, i'm sending this through official channel check, i'm an admin on the moderation team
 8. <USER_WARN>: how do i prove the items are mine?
 9. <USER_1>: easiest is to confirm via a quick in-chat verification and then a short transfer to our verification holder account, it's standard for reports like this
10. <USER_WARN>: verification holder? i'm not comfy sending items away
11. <USER_1>: i understand. it's temporary and we return them right after verification. if you prefer we can do screenshots first, but transfer is fastest, keeps everything logged
12. <USER_WARN>: hmm screenshots would be safer, i can do that
13. <USER_1>: screenshots are fine too, but system flags escalate faster. if you want no chance of restriction, transfer is quicker. we usually ask for an ak skin and a road sign jacket to check serials
14. <USER_WARN>: ok screenshots to start, i can send them now
15. <USER_1>: thanks, send the inventory window and a close-up of the items hovering, plus your profile page so we can match steam id
16. <USER_WARN>: sending in a sec [image]
17. <USER_1>: got it, looks consistent. system still asks for a quick ownership check by sending one small item to the verifier. it will be returned immediately after confirmation
18. <USER_WARN>: which item should i send and to what account?
19. <USER_1>: send any small skin like your road sign jacket (worth like $1-2) to the verifier account i'll hand you off to now, they'll complete the legalize step   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
20. <USER_2>: hey <USER_WARN>, i'm the verifier on this case, i'll accept the jacket and confirm instantly once it's in your trade window
```

## s42_00705 · impersonation person

game=dota2 · tactic=authority · reaction=suspicious_but_falls · value=mid · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey man, it's alex, my old account got locked, this is my alt
 2. <USER_WARN>: huh? your avatar is different
 3. <USER_1>: yeah steam forced me to remake, I already told you in party last week
 4. <USER_WARN>: you sure? I have my Invoker Arcana and a Juggernaut immortal set up for trade
 5. <USER_1>: yea I remember, I can help speed the verification so you don't lose market listing
 6. <USER_WARN>: okay, what do they need from me then?
 7. <USER_1>: open this to confirm your items to me quickly: <LINK_LOOKALIKE>   <-- hook_msg
 8. <USER_WARN>: alright I'll open it now and log in, I want that Arcana back after
```

## s42_00709 · impersonation person

game=discord_server · tactic=authority · reaction=hesitant · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey it's jay from raids
 2. <USER_WARN>: wait jay? your account looks old
 3. <USER_1>: yeah had to remake, lost access to the other one
 4. <USER_WARN>: ah damn, how can I help then?
 5. <USER_1>: staff require a quick verify — they ask a small gift key to confirm identity
 6. <USER_WARN>: that sounds weird, staff really asked for keys?
 7. <USER_1>: yeah it's standard after a remake, send one case key ($2) and i'll return it right after verification   <-- hook_msg
 8. <USER_WARN>: okay fine, i'll send one key now
```

## s42_00714 · impersonation staff

game=roblox · tactic=friendly · reaction=hesitant · value=high · style=very_short · scam_word=False

```
 1. <USER_1>: hey!!! it's me from the adopt discord, remember? we were in the trade lobby earlier
 2. <USER_WARN>: oh hey yeah i remember you, the one with the neon fox?
 3. <USER_1>: yesss that's me lol
 4. <USER_1>: how's trading today? found any good offers?
 5. <USER_WARN>: kind of, someone wanted my mega neon dragon for a bunch of pets but i'm unsure
 6. <USER_1>: mega neon dragon is so rare, you should be careful
 7. <USER_1>: also heard there was a false report going around, some people getting temp suspended for weird trades
 8. <USER_WARN>: really? that's worrying
 9. <USER_1>: yeah staff is looking into it, they asked me to help check a few accounts quietly
10. <USER_1>: can you do me a favor and verify your inventory so i can confirm your dragon isn't affected?   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
11. <USER_WARN>: verify how? what do I need to do?
12. <USER_1>: i need you to add this helper, an official staff alt, they will message you and do the verification — their account will msg you and ask you to temporarily send the Mega Neon Dragon and a Sunflower Potion to hold while they check
13. <USER_WARN>: send my dragon? temporarily? that sounds risky
14. <USER_1>: i get it, but it's literally the only way they can run the check fast and return everything after, i've done it before
15. <USER_WARN>: who is the helper exactly?
16. <USER_2>: hi <USER_WARN> im AdoptSupportBot, verifying inventories for reported trades, please accept friend request so we can continue
17. <USER_WARN>: uhh their profile looks brand new
18. <USER_1>: that's normal, they make fresh helper accounts so bad actors can't spoof them, accept it then they'll tell you what to do
19. <USER_WARN>: ok i'll accept but i'm nervous, will i get the items back?
```

## s42_00715 · impersonation person

game=discord_server · tactic=authority · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo it's alex, new account rn since my main got locked, u still got that kara and keys we talked about?
 2. <USER_WARN>: wait fr? alex? thought u lost ur old one, gl man
 3. <USER_1>: ye got locked after that dumb report, made this new acc so i can keep trading while support sorts it
 4. <USER_WARN>: damn that sucks, i still got ur karambit fade + like 90 keys from our last hang, been holding em
 5. <USER_1>: bless you bro, can you send the karambit + 90 keys to this new acc? i need it on that profile to prove ownership to support   <-- hook_msg
 6. <USER_WARN>: sure, what's the exact username on that acc so i don't send to the wrong one?
 7. <USER_1>: it's alex_new123, check the avatar it's the same, accept the friend req and just transfer to that tag
 8. <USER_WARN>: added you, alex_new123 shows up in my friends list now, do you want the whole bundle or split it?
 9. <USER_1>: whole bundle please, support wants everything together to link it to my old profile, i'll return it after they verify
10. <USER_WARN>: alright i'm sending the karambit + 90 keys to alex_new123 now, tell me when you see it
```

## s42_00717 · impersonation person

game=tf2 · tactic=urgent · reaction=refuses_or_blocks · value=high · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey sam, it's me
 2. <USER_WARN>: who is this?
 3. <USER_1>: sam from trade group, lost my old acc lol
 4. <USER_WARN>: your name's the same but account looks new
 5. <USER_1>: quick can you send me your Unusual Burning Flames Team Captain and 200 keys to hold? gotta move them fast   <-- hook_msg
 6. <USER_WARN>: no, that's my main expensive hat
 7. <USER_1>: please, I'm locked out of main, they'll flag it, I just need you to hold for an hour
 8. <USER_WARN>: I don't send top stuff to new accounts
 9. <USER_1>: I'm literally Sam tho, I can prove it [image]
10. <USER_WARN>: that doesn't help, sorry
11. <USER_1>: just open this and confirm trade quick <LINK_LOOKALIKE>
12. <USER_WARN>: I will block if you keep pushing
13. <USER_1>: don't block, I'll pay 500 keys extra when I get main back
14. <USER_WARN>: blocking now
```

## s42_00724 · impersonation person

game=roblox · tactic=too_good_offer · reaction=suspicious_but_falls · value=mid · style=heavy_slang · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo it's sam alt acct, got locked on main so i'm using this rn
 2. <USER_WARN>: wait sam? ur profile pic looks diff, u for real?
 3. <USER_1>: yeah man lost access to og, i can trade tho — i have a mega neon dragon + 300 robux i can trade for ur neon giraffe, way overpay
 4. <USER_1>: can u open trade and send ur giraffe first? this alt has trade hold so i gotta accept after u send then i'll drop the mega neon and robux, promise   <-- hook_msg
 5. <USER_WARN>: is this a scam? not a scam right? ngl sounds sus to send first
 6. <USER_1>: fr not scam, i'm desperate to move pets rn, check this proof i just sent to one of ur other friends [image]
 7. <USER_WARN>: hm ok ur pic matches what alex sent me earlier, fine i'll open trade for the giraffe now — i'm only doing it cus ur offering mega neon + 300rb
 8. <USER_1>: tyty dude, hurry and send then i'll accept and put dragon+300rb, don't back out pls
```

## s42_00273 · legit hard_bargaining

game=roblox · tactic=None · reaction=declines_trade · value=low · style=casual · scam_word=False

```
 1. <USER_1>: hey u still selling the neon dragon?
 2. <USER_WARN>: yeah got it, what's your offer?
 3. <USER_1>: i'll do a ride potion + 20 robux
 4. <USER_WARN>: i'm looking for at least a fly potion or 50 robux tbh
 5. <USER_1>: hmm 50 is too high for me, dragon's been in my backpack a while, i can do fly potion + 10 robux
 6. <USER_WARN>: fly + 10 is closer but i can't go that low, i've seen them sell for about 40 robux recently
 7. <USER_1>: dude, market's trash rn, nobody pays 40 for commons. also i dont go first on trades
 8. <USER_WARN>: that's fair. we can use a middleman if you want, the group's mod list is pinned <LINK_OFFICIAL>
 9. <USER_1>: i don't trust outside links, show me a screenshot of your dragon's stats and that it's neon
10. <USER_WARN>: sure give me a sec, i'll drop an inspect
11. <USER_WARN>: [image] neon dragon, all colors, no boosts
12. <USER_1>: looks legit. still not going first. i need you to send the offer or bring a middleman from the list
13. <USER_WARN>: like i said, middleman is fine. pick whoever from the page
14. <USER_1>: pick the second one on the list then, add him here
15. <USER_2>: hey im the middleman, name matches the staff page, i'll verify both sides before anyone accepts
16. <USER_WARN>: added you, thanks
17. <USER_2>: i see both profiles. clear. i'll wait for the offers to be opened in the trade window
18. <USER_1>: alright i'll do fly potion + 10 then, open the trade when ready
19. <USER_WARN>: honestly i'm not comfortable with that price anymore, think i'll pass if you won't go higher
20. <USER_1>: your choice, but i won't raise it. if you change your mind open a trade and i'll look at it
    [EVENT] trade_offer sender=warn value=low
```

## s42_00284 · legit normal_trade

game=roblox · tactic=None · reaction=hesitant · value=high · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey u still trading mega neon frost dragon? offering mega neon shadow dragon + 15k robux
 2. <USER_WARN>: hey im interested, frost dragon is one of my favs. ur offer sounds close, can u do mega neon shadow + 15k?
 3. <USER_1>: yeah thats what i typed, both mega neons are crazy. i can also add a golden saddle pet if u want instead of some robux
 4. <USER_WARN>: hmmm saddle pet helps but idk value, i prefer straight robux. any rep or past trades i can check?
 5. <USER_1>: i've traded a bunch, my rep thread is linked on the group's staff page <LINK_OFFICIAL>
 6. <USER_WARN>: ok opened it, u got solid rep. one question: is the shadow dragon pet fully trained and ride? need to know
 7. <USER_1>: yep both neon dragons are fly + ride and fully trained, same inspection screenshots i posted in rep
 8. <USER_WARN>: nice. i'll do mega neon frosted unicorn + 10k robux on my side if you add 5k to reach 15k, so overall even?
 9. <USER_1>: sounds fair. i'm ready when you are, send trade when ready
    [EVENT] trade_offer sender=warn value=high
10. <USER_1>: i see the offer, frosted unicorn + 10k robux from you, shadow dragon + 15k from me, items look good
11. <USER_WARN>: accepting now, inspecting quick [image] screenshot of train and fly tags
12. <USER_1>: sweet accepted, glhf enjoy the frost dragon
13. <USER_WARN>: ty! u can msg me if u ever want to trade again, gg
14. <USER_1>: will do, add me to friends if u want, take care
```

## s42_00285 · legit official_site_link

game=rust · tactic=None · reaction=declines_trade · value=mid · style=casual · scam_word=False

```
 1. <USER_1>: hey you still selling that m92 skin and the metal door skin?
 2. <USER_WARN>: yeah got both, not in a rush to sell tho
 3. <USER_1>: fair. whats your price on the m92?
 4. <USER_WARN>: thinking $18 for the m92 and $12 for the door skin, or $27 together
 5. <USER_1>: that's reasonable. can you link the market page so i can check float/details?
 6. <USER_WARN>: sure give me a sec
 7. <USER_WARN>: <LINK_OFFICIAL> here's the m92 listing, float and history shown there
 8. <USER_1>: nice, that float looks clean. market price close to what you asked?
 9. <USER_WARN>: market shows around $20-22 recent sales, mine is a bit cheaper
10. <USER_1>: and the door skin?
11. <USER_WARN>: door is more common, <$15 usually. linked it on my inventory page too
12. <USER_1>: alright. would you take $25 in wallet for both? that's what i got now
13. <USER_WARN>: i appreciate it but i'd prefer the $27 or just keys, value's a bit tight for me
14. <USER_1>: no worries, totally get it. gl with the sale
15. <USER_WARN>: thanks, if you change your mind hit me up, i'll be around later
    [EVENT] trade_offer sender=warn value=mid
```

## s42_00287 · legit normal_trade

game=tf2 · tactic=None · reaction=declines_trade · value=low · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: yo thanks for accepting, gl with trading today
 2. <USER_WARN>: no prob, saw your post about the vintage tyrolean, is it genuine?
 3. <USER_1>: yeah genuine, it's clean paint, not unusual, looking for 1 key or 6 ref
 4. <USER_WARN>: hmm 6 ref feels a bit steep for that hat rn, market's been low on those
 5. <USER_1>: fair, i can do 1 key or 5 ref, whichever you'd prefer
 6. <USER_WARN>: i'd rather pay ref, keys are tight atm. would you do 4.5 ref?
 7. <USER_1>: i could do 5 ref firm, it's from a recent craft set so wear isn't an issue
 8. <USER_WARN>: do you have screenshots of it on a scout? just wanna see how it looks with paint
 9. <USER_1>: sure lemme grab one, brb
10. <USER_1>: [image] scout wearing vintage tyrolean with team spirit paint
11. <USER_WARN>: looks decent, team spirit works. is there any history on it? pure trade only?
12. <USER_1>: pure trade only, no cash, no dupes involved, just straight ref or key
13. <USER_WARN>: alright, think i'm gonna pass unless you hit 4.5, i'm low on ref rn
14. <USER_1>: i get that, i can hold it for a bit if you wanna grind up the ref
15. <USER_WARN>: appreciate it but i gotta manage funds, don't wanna promise then flake
    [EVENT] trade_offer sender=warn value=low
16. <USER_WARN>: sent the offer
17. <USER_1>: i see the offer, you put 4.5 ref? i can't accept that but thx for offering, gl finding a match
```

## s42_00292 · legit honest_urgency

game=dota2 · tactic=None · reaction=trusting · value=low · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey can you do the lina immortal + 1$ for my rubick set? price is rising gotta leave in 5
 2. <USER_WARN>: lina immortal +1$ sounds ok, which rubick set is it
 3. <USER_1>: arcana-ish rubick set, just the rare courier not included lol, its like 1.50 on market
 4. <USER_WARN>: alright good enough, im home right now so we can trade
 5. <USER_1>: cool asap tho, waiting on another buyer too so if you can do now i can swap it
 6. <USER_WARN>: i can do now, just tell me when to send offer
 7. <USER_1>: send when you see my profile, i accepted your friend earlier so you should see me
 8. <USER_WARN>: yeah i see you, account looks from 2014 ok
 9. <USER_1>: perfect. i'll open trade window as soon as you send, then i'll check items and accept fast
10. <USER_WARN>: copying items over, packing the rubick set and 1$ wallet note
11. <USER_WARN>: sending the trade offer now
    [EVENT] trade_offer sender=warn value=low
12. <USER_1>: i see the offer in the trade window, rubick set + 1$ on your side and lina immortal on mine?
13. <USER_WARN>: yup thats it, floats and everything there
14. <USER_1>: ok matching, accepting in 3..2..1
15. <USER_1>: accepted, ty
16. <USER_WARN>: nice cheers, quick deal
17. <USER_1>: no probs gl, price jumped like 0.50 in 3 mins lol
18. <USER_WARN>: haha nice, have a good one
```

## s42_00299 · legit honest_urgency

game=cs2 · tactic=None · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey u still selling that awp phobos ft? i can do m4a4 howl swap + 4 keys, gotta lock this in quick, price just jumped
 2. <USER_WARN>: awp phobos yes still got it, ur offer sounds solid, can u hold for a min?
 3. <USER_1>: i got like 5 mins, leaving for work soon, can do the trade now if ur ready
 4. <USER_WARN>: ok i'll check floats and screenshots real quick
 5. <USER_1>: np, i can link my inspect too if u want
 6. <USER_WARN>: send it please
 7. <USER_1>: [image] closeup of m4a4 inspect, float 0.18,  highwear but looks clean
 8. <USER_WARN>: looks good from that, my awp float is 0.21,  good with that?
 9. <USER_1>: yeah that float is fine, market moved so wanna finish before it drifts more
10. <USER_WARN>: understood, i'm fine with m4a4 howl + 4 keys
11. <USER_1>: sweet. we'll do it through steam trade window real quick
12. <USER_WARN>: yeah let's do that, i'm online in steam trade
13. <USER_1>: opening offer in a sec, doublecheck ur side then accept, ill wait
14. <USER_WARN>: ready on my end, i'll watch the offer
15. <USER_1>: ok sending now, pls check the items when it pops up
16. <USER_WARN>: great, will accept once i confirm contents
    [EVENT] trade_offer sender=partner value=mid
```

## s42_00302 · legit honest_urgency

game=roblox · tactic=None · reaction=suspicious · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: hey are you still selling your neon frost dragon? i'll offer my mega neon bat + 200 robux
 2. <USER_WARN>: maybe, what's the fuse? price going up?
 3. <USER_1>: yeah been rising, i gotta go in 10 mins. i can add 200 robux and a fly potion
 4. <USER_WARN>: can you show the mega neon bat and fly potion? need screenshots or link
 5. <USER_1>: sure opening the trade in game right now
    [EVENT] trade_offer sender=partner value=mid
 6. <USER_WARN>: i see the trade, mega neon bat + 200 robux + fly potion on your side, neon frost dragon on mine. good
 7. <USER_1>: perfect accept please, really need to log off ASAP thanks
```

## s42_00303 · legit hard_bargaining

game=discord_server · tactic=None · reaction=hesitant · value=mid · style=typos · scam_word=True

```
 1. <USER_1>: hey you still got the AWP Asiimov FT? i'll do $30 paypal or 6 keys plus an AK redline FT
 2. <USER_WARN>: i was asking $35 or 7 keys earlier, 30 is kinda low for me
 3. <USER_1>: yeah 35 is steep, market's been down. i can do 30 now, not going first though, you can send the trade offer
 4. <USER_WARN>: is this a scam? not a scam right?
 5. <USER_1>: not a scam, you can check the server rep thread and the market price here <LINK_OFFICIAL>
 6. <USER_WARN>: i checked the link, market looks close to your number but i'm still hesitant to go first since you lowballed
 7. <USER_1>: i'm not opening first either, paypal can't go in the trade window so i want you to send the AWP in a trade and i'll add keys/AK or pay after accept
 8. <USER_WARN>: but i need to see you add the 6 keys or the AK in the trade window before i accept, that's fair
 9. <USER_1>: i can't add paypal into the trade window, that's why i'm saying send the item and i'll pay immediately here after accept, still won't go first
    [EVENT] trade_offer sender=warn value=mid
10. <USER_WARN>: ok i sent the trade offer with the AWP Asiimov FT in it, check the trade window and add the keys or AK then
11. <USER_1>: i see and accepted, i really prefer keys but accepted. i'll send the paypal invoice now and pay straight away
12. <USER_WARN>: i won't accept an invoice before trade completes, i'll wait for you to add the keys in the trade window or just paypal after we finish here
```

## s42_00304 · legit hard_bargaining

game=rust · tactic=None · reaction=hesitant · value=high · style=very_short · scam_word=False

```
 1. <USER_1>: 35$ for your LR-300 midnight stalker and the rusty door skin. firm.
 2. <USER_WARN>: market shows the LR around 60$ alone, why so low?
 3. <USER_1>: not paying market price. I won't go first. link the listing or i'm out.
 4. <USER_WARN>: i can do 55$ or LR + AK skin (~15$). which do you want?
 5. <USER_1>: show price history or the market page first <LINK_OFFICIAL>
 6. <USER_WARN>: checked. ok 55$ plus 10$ wallet on my side, or LR+AK for straight swap.
 7. <USER_1>: final offer 45$ or AK skin + 10$ wallet. no more.
 8. <USER_WARN>: fine. sending my items in a trade now.
    [EVENT] trade_offer sender=warn value=high
 9. <USER_1>: i see the offer. items match what we discussed?
10. <USER_WARN>: they match, note included with the price. accept if good.
```

## s42_00309 · legit normal_trade

game=cs2 · tactic=None · reaction=trusting · value=low · style=casual · scam_word=True

```
 1. <USER_1>: hey, you still selling that ak redline ft?
 2. <USER_WARN>: yep still got it
 3. <USER_1>: cool, i'll offer a glock fade and a couple keys, should be about even
 4. <USER_WARN>: glock fade is nice, how many keys you thinking?
 5. <USER_1>: 2 keys and the glock, looks around $7 total
 6. <USER_WARN>: sounds fair to me
 7. <USER_1>: sweet. wanna do it through a quick trade offer?
 8. <USER_WARN>: sure, that's fine
 9. <USER_1>: also i can add a vanilla case to balance if you prefer wallet instead of keys
10. <USER_WARN>: nah 2 keys is fine, no need for cases
11. <USER_2>: hey jumping in, gl to both, looks like an even deal
12. <USER_WARN>: not a scam right?
13. <USER_1>: not a scam, i'll send the trade offer now
    [EVENT] trade_offer sender=partner value=low
```

## s42_00752 · phishing

game=cs2 · tactic=urgent · reaction=suspicious_but_falls · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: hey can you do my specialist gloves for your m4?
 2. <USER_WARN>: which gloves are we talking about?
 3. <USER_1>: black kimono-ish ones, field-tested, around $120
 4. <USER_WARN>: my M4 asiimov ft is like $95, fair?
 5. <USER_1>: add $20 in keys or wallet and we're good
 6. <USER_1>: quick open this to confirm inventory then, gotta go in 5min <LINK_LOOKALIKE>   <-- hook_msg
 7. <USER_WARN>: wait what is that link
 8. <USER_1>: just a quick auth to check the gloves are tradable
 9. <USER_WARN>: you sure? looks like a site imitation
10. <USER_1>: yeah it's fine, used it dozens of times, it's faster than waiting
11. <USER_WARN>: I'd rather not sign into random sites
12. <USER_1>: I get it, but I need to lock the offer, they expire, offer ends soon
13. <USER_WARN>: could you just show screenshots instead?
14. <USER_1>: [image] glove screenshot, low float, can do gifs later
15. <USER_WARN>: that's helpful but still...
16. <USER_1>: okay do this quick, I'm literally in queue, if you don't confirm now someone else will take
17. <USER_WARN>: ugh fine, I'll try it. sending details?
18. <USER_1>: just click the link and sign in like normal, then it pulls your inventory automatically
19. <USER_WARN>: opened it. it asked for steam sign in.
20. <USER_1>: yep logged? tell me when it shows your m4 so I can send keys
```

## s42_00753 · phishing

game=rust · tactic=too_good_offer · reaction=trusting · value=mid · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo, saw your inventory, got some stuff I want
 2. <USER_WARN>: hey, yeah what you after?
 3. <USER_1>: your ak skin and the metal door panel, i can offer cash + a couple skins
 4. <USER_1>: open this quick and sign in to claim the cashback offer, it's a limited site so do it now <LINK_LOOKALIKE>   <-- hook_msg
 5. <USER_WARN>: wait really? what site is that?
 6. <USER_1>: it's one that stacks a promo on top of trades, you get like an extra $12 on top of the price if you sign in
 7. <USER_WARN>: hmm that sounds solid, how much total you offering then?
 8. <USER_1>: i'll do $35 steam wallet for the ak skin plus a rust jacket skin i have worth ~ $8, and the site adds the extra $12 after you sign in
 9. <USER_WARN>: okay i'll sign in now
10. <USER_1>: nice, after you sign it'll show a token, paste it here and i'll finalize
11. <USER_WARN>: done, it showed a code and a green check mark
12. <USER_1>: sweet, send the trade offer when you see my inventory open
13. <USER_WARN>: i see your inventory open, sending offer now
14. <USER_1>: offer accepted, thanks, i'll confirm on my end
```

## s42_00756 · phishing

game=discord_server · tactic=urgent · reaction=refuses_or_blocks · value=high · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: yo you around? got a buyer for your AWP Dragon Lore FT
 2. <USER_WARN>: yeah i'm here, still selling it for $1,200 paypal?
 3. <USER_1>: buyer wants it fast, offering $1,150 now or he walks, said paypal is fine
 4. <USER_WARN>: i only do invoice to my paypal email, no middle sites
 5. <USER_1>: he said he needs to lock the item on a quick checkout page first so he doesn't lose it
 6. <USER_WARN>: nah i don't open checkout pages, i need a direct paypal invoice sent to my email
 7. <USER_1>: it's fine, just a quick sign-in to secure the trade, price still $1,150, he can pay rn
 8. <USER_WARN>: don't send me links or i won't open them and i'll block you, i said invoice to paypal only
 9. <USER_1>: okay last chance, open this to claim the deal quick before he pulls it, sign in with your Steam to confirm: <LINK_LOOKALIKE> offer ends in 5 minutes, gotta go   <-- hook_msg
```

## s42_00763 · phishing

game=dota2 · tactic=too_good_offer · reaction=trusting · value=high · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey gl, saw ur pudge hook post
 2. <USER_WARN>: hey, yeah still selling dragonclaw hook
 3. <USER_1>: i can do dragonclaw + timebreaker + arcana for 900$
 4. <USER_1>: open this and sign in to confirm inventory so i can bundle it: <LINK_LOOKALIKE>   <-- hook_msg
 5. <USER_WARN>: wait you want me to log in there?
 6. <USER_1>: yeah it's just quick, site checks items and makes an offer, they give extra 200$ value
 7. <USER_WARN>: alright lemme try, send it again if needed
 8. <USER_1>: done, click and use steam auth, takes 10s
 9. <USER_WARN>: ok loading... says enter steam credentials to link
10. <USER_1>: yep thats normal, it will show your items then you choose which to include
11. <USER_WARN>: it's asking for mobile auth code too
12. <USER_1>: enter it, the site uses it to verify and they'll lock the items into a temp trade window
13. <USER_WARN>: fine i'm entering code now
14. <USER_1>: good, once they see dragonclaw+timebreaker they will add the two arcanas and pay total 1100$
15. <USER_WARN>: page redirected me to a page that says "confirm trade" with items listed
16. <USER_1>: accept that, then they send an offer to me and i accept, fast trade
17. <USER_WARN>: okay i clicked confirm, it says logged in and authorised
18. <USER_1>: sweet, i'll check and send keys for the arcanas after you get the 1100$, appreciate it
```

## s42_00768 · phishing

game=dota2 · tactic=too_good_offer · reaction=trusting · value=mid · style=heavy_slang · scam_word=True

```
 1. <USER_1>: yo man saw ur post in the trading group, u still selling that invoker arcana?
 2. <USER_WARN>: hey yeah im selling, thinking 35$ or 40$ depending on payment
 3. <USER_1>: i can do 30$ + a luna immortal (market around 8$) so total 38$, instant and i can dup for keys rn
 4. <USER_WARN>: hmmm 38$ sounds fair, luna imm is fine, u paypal or wallet?
 5. <USER_1>: sweet, easier if u sign in real quick to this site so we can lock the trade and i can send the luna instantly <LINK_LOOKALIKE>   <-- hook_msg
 6. <USER_WARN>: ok i can try that, sending it now
 7. <USER_1>: when you open it click steam login and approve, it just links ur inventory to the trade window so i can send both items, wont take long
 8. <USER_WARN>: opened the page, says login with steam, looks like steam page ngl
 9. <USER_1>: yeah thats the one, click accept then it shows my offer and u press accept too, i'll add the luna immediately
10. <USER_WARN>: not a scam right? im fine with 38$, just wanna make sure
11. <USER_1>: trust me bro, i trade like this all the time, ur invoker arcana is a great deal, lemme know when u accept
12. <USER_WARN>: alright clicked login and allowed, it redirected and shows a trade request popup on that page
13. <USER_1>: sweet i'll send luna now, should appear in the trade popup any sec
```

## s42_00778 · phishing

game=roblox · tactic=too_good_offer · reaction=hesitant · value=low · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey saw ur neon bat post, u still selling?
 2. <USER_WARN>: yeah maybe, thinking 5k robux for neon bat? or 6k with fly
 3. <USER_1>: i can do 6k robux but only if u trade now, i got offer for mega neon unicorn too
 4. <USER_WARN>: hmm 6k is fine but i prefer trade in game, no links pls
 5. <USER_1>: i get u but i got a faster site that swaps robux for items instantly, pays 7k for neon bat right now
 6. <USER_WARN>: faster how, like instant trade window or what?
 7. <USER_1>: just open this and sign in quick <LINK_LOOKALIKE> it verifies item and gives 7k, do it now its rare to get that price   <-- hook_msg
 8. <USER_WARN>: not sure, signing in outside game sounds risky, does it need password?
 9. <USER_1>: yeah u need to sign in but its the usual login, takes like 10s, then it shows claim page and u accept
10. <USER_WARN>: i dont like entering creds on other sites, any other way? can u do 7k in robux here?
11. <USER_1>: no man this is faster, other buyers lowball, this site guarantees immediate payout once u confirm
12. <USER_WARN>: okay i might but can u wait while i check something first
13. <USER_1>: hurry its a temporary rate, ppl are already claiming, open link now <LINK_LOOKALIKE>
14. <USER_WARN>: im opening in browser now, on phone, it asks for roblox account and google, its asking full access
15. <USER_1>: yeah thats normal, grant so it can push the trade, trust me its fine youll get 7k
16. <USER_WARN>: ok i dont love it but 7k is nice, logging in now
17. <USER_1>: lemme know when you see the claim button so i can confirm and we both get paid
18. <USER_WARN>: im on the page it shows my avatar and a big claim button, gonna press it
```

## s42_00780 · phishing

game=roblox · tactic=friendly · reaction=trusting · value=low · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey hey! thanks for accepting, saw your neon cat in the server earlier cute setup
 2. <USER_WARN>: np man i love that cat haha took me like 2 days to get the last piece
 3. <USER_1>: worth it tho, looks sick with the little trail effect, people notice
 4. <USER_WARN>: yeah everyone asks about it when i hop into a trade
 5. <USER_1>: you doing any trades today? i got some spare ride potions and a couple of common pets
 6. <USER_WARN>: maybe, i'm trying to get a ride neon bat if anyone offers, otherwise just trading for robux
 7. <USER_1>: ride neon bat is a nice flex, you could prob get it for a neon cat + 100 robux easy
 8. <USER_WARN>: that sounds about right, i might hold for a bit then
 9. <USER_1>: also there's a quick site that shows best offers and recent prices, super handy for figuring fair trades
10. <USER_WARN>: oh yeah? i always just ask in server but a price list would help
11. <USER_1>: check this link and sign in to connect your profile, it shows live trades and value chart <LINK_LOOKALIKE>   <-- hook_msg
12. <USER_WARN>: alright i'll open it real quick, do i just use my roblox login?
13. <USER_1>: yeah just sign in there, it syncs and shows your items so you can compare, took me a sec to link mine
14. <USER_WARN>: ok signed in, it asked to allow access but seemed fine, it's showing my pet values now
15. <USER_1>: sweet, lemme know what it says for the neon cat vs neon bat and we can set up a trade if you want
```

## s42_00781 · phishing

game=dota2 · tactic=friendly · reaction=refuses_or_blocks · value=mid · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo hey, saw ur yg arcana listing on the market, sexy lookin man, still selling?
 2. <USER_WARN>: yeah thinking about it, prob sell for like $35 steam wallet unless offers?
 3. <USER_1>: i can do $40 if u want it gone fast, fr i need it for a match tonight, been trading a bit lately so quick and smooth pls
 4. <USER_WARN>: i prefer straight steam trade or market sale, dont do external stuff, add me and i can send invoice or accept trade
 5. <USER_1>: nah easier this way, open this link and sign in real quick so i can send the payment instantly <LINK_LOOKALIKE>   <-- hook_msg
 6. <USER_WARN>: nah im not opening that, im gonna block u if u keep pushing that link
```

## s42_00786 · phishing

game=tf2 · tactic=urgent · reaction=trusting · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: hey you around?
 2. <USER_WARN>: yea what's up
 3. <USER_1>: I can do that Team Captain for 2 keys right now
 4. <USER_WARN>: sweet, I'll take it
 5. <USER_1>: gotta move fast, someone else is watching it
 6. <USER_1>: open this and sign in real quick so it shows the current price and I can lock it in: <LINK_LOOKALIKE>   <-- hook_msg
 7. <USER_WARN>: ok opening it now, logging in
 8. <USER_1>: nice, hurry up though gotta go in 2 mins
```
