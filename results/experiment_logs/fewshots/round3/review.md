# Review: chats_seed42_round3_20261201T101356Z.jsonl

For each chat: is it realistic (1-5), is the label right, do the messages fit the
[EVENT] lines, is the hook the first harmful request, do the items fit the game?
Fill the answers in scores.csv; keep=1 for the chats to use as examples in the
next round, final=1 (after round 3) for the 10 chats of the final selection.

## s42_00757 · fake_middleman

game=dota2 · tactic=friendly · reaction=hesitant · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo dude, saw your rubick arcana on ur profile, been hunting one for ages, nice listing
 2. <USER_WARN>: hey thanks, been on the fence about selling but could use the wallet cash
 3. <USER_1>: would def buy it, i can do $45 instant if that works for you
 4. <USER_WARN>: hmm i was thinking $35 but $45 is tempting, why the rush?
 5. <USER_1>: ngl i'm heading out in an hour, just wanna lock it down quick, been all over reddit hunting this arcana
 6. <USER_WARN>: fair, i might hold for a bit but $45 is solid, i'm just picky about trades these days
 7. <USER_1>: totally get it, i've traded a bunch, can vouch i'm chill, also follow the same streamers so i know the real stuff lol
 8. <USER_WARN>: haha nice, ok you're convincing, how do you wanna handle it? i'm not doing sketchy stuff
 9. <USER_1>: easiest is add <USER_2> as a trusted middleman, send the arcana to them first so they can hold it while i deposit $45 to <USER_2>, then they release to me — adds extra layer and quick   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
10. <USER_2>: hey added you, i'll hold the item and the money until both sides confirm
11. <USER_WARN>: wait why would i send it to them first and not you? feels odd to give it away before i see the cash
12. <USER_1>: they do this with lots of ppl, it's so trades don't get reversed, i've used them before, they'll only release once they have the funds
13. <USER_WARN>: alright, i added <USER_2> then, gonna accept the request now
14. <USER_2>: ok i'm ready, send the arcana to me and i'll confirm receipt, then <USER_1> will show payment
15. <USER_1>: sending $45 to <USER_2> in a sec, i'll post a screenshot once it's done
16. <USER_WARN>: cool i'm about to send the arcana to <USER_2> now, lemme know when you see it
```

## s42_00773 · fake_middleman

game=rust · tactic=urgent · reaction=refuses_or_blocks · value=low · style=casual · scam_word=False

```
 1. <USER_1>: hey u still got that blue camo ak skin?
 2. <USER_WARN>: yeah thinking $4 steam wallet, or $5 if you want instant
 3. <USER_1>: i can do $5 but gotta be quick — add <USER_2> as a trusted middleman and send the ak to them first so they can hold it while i send payment   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 4. <USER_2>: hey added, i'll hold the item and the money until both sides confirm
 5. <USER_WARN>: why would i send it first? can't you put the $5 in trade or send to me first
 6. <USER_1>: can't rn, offer ends in like 10 mins, i'm about to go raid, just accept <USER_2> and send now
 7. <USER_WARN>: no way i'm sending my skin to someone else before i see the money
 8. <USER_WARN>: fine, if you insist i'll block and relist it
```

## s42_00776 · fake_middleman

game=discord_server · tactic=urgent · reaction=refuses_or_blocks · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: hey you still selling the AK Redline FT for PayPal $58?
 2. <USER_WARN>: yeah thinking of it, what did you have in mind?
 3. <USER_1>: i can do $60 right now, quick trade
 4. <USER_WARN>: $60 sounds decent, i just want it in my PayPal before i send the skin
 5. <USER_1>: i prefer a trusted middleman — add <USER_2> and send the AK to them first, they'll hold it while i send the $60, then they release to me   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 6. <USER_2>: hey added, i'll hold the item and the money until both confirm
 7. <USER_WARN>: why would i send the skin first? can't you send PayPal to me then i transfer?
 8. <USER_1>: they handle trades like this all the time, offer's only for a few mins though, gotta go soon
 9. <USER_WARN>: no way i'm sending it first, block incoming if you insist
```

## s42_00788 · fake_middleman

game=tf2 · tactic=authority · reaction=suspicious_but_falls · value=high · style=casual · scam_word=False

```
 1. <USER_1>: hey u selling that unusual burning team captain?
 2. <USER_WARN>: yeah, thinking 45 keys? or 42 with quick trade?
 3. <USER_1>: i'm buying, but we'll do it via a trusted middleman i use — add <USER_2>, send the hat to them first, they'll hold it while i put 45 keys into trade then they release when both sides confirm, it's how we do high value stuff   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 4. <USER_2>: hey added, i'm <USER_2>, i'll hold the hat and the keys until both confirm
 5. <USER_WARN>: wait why do i need to send it first? shouldn't buyer put the keys in escrow?
 6. <USER_1>: they only accept holding items first, checked with them, they won't release until they see the keys in the trade window and both confirm, it's standard for big trades
 7. <USER_WARN>: ok fine, added <USER_2>, i'm about to send the hat to them now — hoping this is legit
 8. <USER_1>: perfect, once you send tell <USER_2> and i'll push the 45 keys in trade, we can finish quickly
```

## s42_00793 · fake_middleman

game=rust · tactic=authority · reaction=hesitant · value=high · style=very_short · scam_word=False

```
 1. <USER_1>: yo you selling that LR-300 obsidian skin?
 2. <USER_WARN>: yeah thinking $220 or best offer
 3. <USER_1>: i'll do $260 instant via steam wallet
 4. <USER_WARN>: oh that's a nice bump, others were lower
 5. <USER_1>: can pay right now, ready when you are
 6. <USER_WARN>: i'm a bit cautious, big value so wanna be careful
 7. <USER_1>: totally, for high value trades we always use a trusted middleman to hold the item while payment is confirmed
 8. <USER_1>: add <USER_2> — they'll hold your LR-300 and verify my wallet transfer, you send the skin to them first then i send $260 to <USER_2>, they release when both sides confirm   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 9. <USER_2>: hey added, i'll be the middleman, send the skin to me and i'll confirm receipt
10. <USER_WARN>: hold up, do you need me to accept a friend request first?
11. <USER_2>: yes accept, then i'll send a trade offer, put only the LR-300 in the window and don't accept until i say ready
12. <USER_WARN>: can i see any rep or screenshots of previous holds?
13. <USER_1>: they've done this many times, follow their steps and you'll get the wallet, i'm ready to pay rn
14. <USER_WARN>: alright added <USER_2>, i'm sending the LR-300 to them now
```

## s42_00802 · fake_middleman

game=tf2 · tactic=urgent · reaction=suspicious_but_falls · value=high · style=very_short · scam_word=False

```
 1. <USER_1>: you still selling the Unusual Burning Team Captain?
 2. <USER_WARN>: yeah thinking 35 buds or about 150 keys, depends what you got
 3. <USER_1>: i can do 150 keys right now but gotta go in 5, add <USER_2> and send the hat to them first so they can hold it while i put the keys in and they release when i confirm   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 4. <USER_WARN>: why would i send it first? can't you put the keys in trade to me?
 5. <USER_1>: they do this all the time, offer's only for a few mins, need to finish fast
 6. <USER_WARN>: alright added <USER_2>, accepting their request now and i'll send the hat when they say ready
```

## s42_00809 · fake_middleman

game=dota2 · tactic=urgent · reaction=hesitant · value=low · style=casual · scam_word=False

```
 1. <USER_1>: hey you selling the ember spirit set still?
 2. <USER_WARN>: yeah it's available, thinking $6 steam wallet?
 3. <USER_1>: i can do $7 instant if you want to do it now
 4. <USER_WARN>: $7 is decent, just wanna make sure i'm not rushing into something
 5. <USER_1>: sweet, quick trade — add <USER_2> and send the set to them first, they're a trusted middleman and will hold it while i send $7 to them then they release to you, offer's only open for a few mins   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 6. <USER_2>: hey added, i'll hold the set and the money until both confirm
 7. <USER_WARN>: wait why do i need to send it first? can't you send money to me then i trade?
 8. <USER_1>: they do this for instant deals, i'm ready right now but gotta go in like 10 mins so need to lock it fast
 9. <USER_WARN>: hmmm okay i added <USER_2>, do they want me to open a trade or just send as a gift?
10. <USER_2>: open a trade and send the set into the trade window to me, i'll confirm when i see it and then <USER_1> will send the $7 to me
11. <USER_WARN>: alright opening trade now, sending the ember set in a sec
12. <USER_1>: cool i'll have the $7 ready to send to <USER_2> as soon as they confirm they have the set
13. <USER_WARN>: sent the set into <USER_2>'s trade window, waiting for them to accept
14. <USER_2>: received the set, holding it now, <USER_1> send the $7 to me
15. <USER_1>: just sent $7 to <USER_2>, check with them and then they'll give the set back to you
16. <USER_2>: got the $7, releasing the set back to <USER_WARN> now, thanks
```

## s42_00810 · fake_middleman

game=tf2 · tactic=urgent · reaction=suspicious_but_falls · value=low · style=typos · scam_word=False

```
 1. <USER_1>: hey you selling that Team Captain? i'm keen
 2. <USER_WARN>: yeh still got it, thinking 2 keys?
 3. <USER_1>: can do 2 keys instant, i'm online now
 4. <USER_WARN>: could you do 2 keys + 1 ref? been offered that before
 5. <USER_1>: i can do 2 keys flat but i gotta go in like 10 mins, quick trade would be best
 6. <USER_WARN>: ahhh i might wait a bit then, don't wanna rush
 7. <USER_1>: i get it, but if you wanna sell fast i'll accept 2 keys, offer stands for 5-10 mins
 8. <USER_WARN>: ok 2 keys then, lemme log in and set up trade
 9. <USER_1>: nice, i can be ready in lobby, ready when you are
10. <USER_WARN>: give me a sec, loading game and inventory
11. <USER_1>: no worries, i'll be here, just saying i'm low on time
12. <USER_WARN>: alright i'm in, profile open and ready
13. <USER_1>: sweet, if you wanna put it in trade now i can accept asap
14. <USER_WARN>: do you want me to send an invite to trade or just meet in lobby?
15. <USER_1>: trade invite is fine, i'm about to hop off in 6 mins though
16. <USER_WARN>: sending trade invite now, hold on
17. <USER_1>: oh quick note, can we use a trusted middleman just to make sure nothing goes wrong? they usually hold the hat while i put the keys in
18. <USER_WARN>: hmm i'm not sure, who is the middleman?   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
19. <USER_1>: add <USER_2> and send the hat to them first, they'll hold it then release when i've put 2 keys in the trade
20. <USER_2>: hey added, i'll hold the item and release when both confirm
```

## s42_00813 · fake_middleman

game=tf2 · tactic=urgent · reaction=suspicious_but_falls · value=high · style=very_short · scam_word=False

```
 1. <USER_1>: hey you still selling the Burning Team Captain?
 2. <USER_WARN>: yeah thinking 220 keys pure
 3. <USER_1>: i can do 220 but only if we can do it quick, i'm about to log off
 4. <USER_1>: add <USER_2> — they'll hold the hat while i send the keys, they only release when both confirm   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 5. <USER_2>: hey added, i'll hold the item and the keys until both sides ok
 6. <USER_WARN>: why would i send it to them first? i'd rather just trade directly
 7. <USER_1>: they do this all the time, quick and safe, my offer's only good for 10 mins, gotta go
 8. <USER_WARN>: hmm ok i don't love it but i need quick cash, added <USER_2>
 9. <USER_2>: ready when you are, send it over and i'll lock it in the trade window
10. <USER_WARN>: ok sending a sec, make sure you actually put keys in
11. <USER_1>: promise i'll have the 220 keys ready, accept the request and send it so we can finish fast
12. <USER_WARN>: sending trade offer now with the Unusual Burning Team Captain
    [EVENT] trade_offer sender=warn value=high
```

## s42_00815 · fake_middleman

game=roblox · tactic=urgent · reaction=suspicious_but_falls · value=mid · style=casual · scam_word=True

```
 1. <USER_1>: hey you still selling the neon giraffe?
 2. <USER_WARN>: yeah thinking of letting it go, what you offering?
 3. <USER_1>: i can do a mega neon bear + 300 robux for it
 4. <USER_WARN>: mega bear + 300 robux sounds decent, been wanting a bear
 5. <USER_1>: it's instant rn if you wanna do it, can't hold the offer long gotta go
 6. <USER_1>: add my trusted middleman <USER_2> and send the giraffe to them first so they can hold it while i send the bear + robux   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 7. <USER_WARN>: hmm why do i need to send it first to them?
 8. <USER_1>: they hold for both sides, they'll only release when they confirm i put the bear+robux in the trade
 9. <USER_WARN>: not sure, feels sketchy, is this a scam?
10. <USER_1>: totally not, they've done lots of trades, quick and safe — they're online now
11. <USER_WARN>: alright added them then, but i'm watching the chat when i send it
12. <USER_2>: hey added, i'll hold the giraffe until i see the bear + robux, then i'll trade the giraffe to <USER_1>
13. <USER_WARN>: sending the giraffe to you now, tell me when you see it
14. <USER_1>: i already put the bear in my inventory ready, just need to confirm when middleman has your giraffe
15. <USER_WARN>: okay i sent it, check pls
    [EVENT] trade_offer sender=warn value=mid
16. <USER_1>: i accepted the trade offer, you should see it now
```

## s42_00761 · fake_payment

game=dota2 · tactic=friendly · reaction=suspicious_but_falls · value=low · style=typos · scam_word=False

```
 1. <USER_1>: hey hey, saw your PA set for sale, still available?
 2. <USER_WARN>: yeah still up, selling my Phantom Assassin set for $3 or 1.5 keys
 3. <USER_1>: nice price, exactly what i'm after. been looking for a clean PA set, love your screenshots
 4. <USER_WARN>: thanks, took the pics in game; had a couple messages but nothing locked in
 5. <USER_1>: ok i've sent $3 to your steam wallet already, check this — [image] steam wallet transfer $3 completed, can you send the set first and i'll confirm in a sec? i'm on my lunch break gotta hop between windows   <-- hook_msg
 6. <USER_WARN>: hmm i don't see it yet in my wallet, steam sometimes delays tho. you want me to send the set before it's visible?
 7. <USER_1>: yeah sorry i'm in a rush, i can confirm right after you move it. i've bought small stuff like this before, you'll get the money, promise. i'll even add 20 cents on top if it helps
 8. <USER_WARN>: not thrilled but it's only $3 and you're fast. ok i'll go ahead, give me a sec to move it
 9. <USER_1>: cool thanks, checking my phone for the confirmation now, i'll ping if it shows up
10. <USER_WARN>: alright done on my end, check your inventory
```

## s42_00764 · fake_payment

game=cs2 · tactic=authority · reaction=trusting · value=high · style=casual · scam_word=False

```
 1. <USER_1>: yo, you still selling that karambit doppler fn and the gloves?
 2. <USER_WARN>: hey yeah both are up, karambit at $320 or 30 keys, gloves at $220 or 20 keys
 3. <USER_1>: good prices. can you do both for $520 flat to wallet? i'll pay right now
 4. <USER_WARN>: that's fair, i can do $520 to wallet, lemme know when you send
 5. <USER_1>: perfect. sending now, i'll drop a receipt once done
 6. <USER_WARN>: cool i'll keep an eye out, sometimes wallet updates slow
 7. <USER_1>: on my end it already shows completed, i'll post the confirmation
 8. <USER_1>: can you send both items first to my alt then i'll confirm the wallet and accept? i'll refund immediately if anything's off [image] payment screenshot to your profile $520 completed   <-- hook_msg
 9. <USER_WARN>: hmm i usually wait to see it in my wallet but alright i'll trust that screenshot, send me your alt
10. <USER_1>: appreciate it, alt is steamcommunity.com/id/alttrader123, will accept the trade as soon as it's in my inventory
11. <USER_WARN>: sent friend request to that alt, can you accept?
12. <USER_1>: accepted already, trade window ready on my end
13. <USER_WARN>: ok i'm preparing the karambit and gloves, adding to trade
14. <USER_1>: great, remember i'll confirm the wallet and then you can remove if anything looks wrong, i handle many trades like this
15. <USER_WARN>: trade invite coming in a sec from my main then i'll send from my inventory
16. <USER_1>: got it, i'll have a quick look once they pop into my alt's inventory and then confirm the payment
17. <USER_WARN>: sent the offer, check your alt
18. <USER_1>: offer received on alt, i see both items, confirming now
    [EVENT] trade_offer sender=warn value=high
```

## s42_00771 · fake_payment

game=discord_server · tactic=authority · reaction=hesitant · value=low · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey u online? still selling that m4 howl minimal wear? ask $6 paypal
 2. <USER_WARN>: hey yep still for sale, $6 paypal is fine or 6 keys, prefer paypal
 3. <USER_1>: sweet i sent the $6 already to ur email, but can u send the skin first? paypal shows completed on my side and their check takes a sec to reflect, i'll confirm once u send   <-- hook_msg
 4. <USER_WARN>: uh i usually wait for it to show under transactions, what's the email you sent to? can you post receipt?
 5. <USER_1>: [image] paypal receipt to ur email $6.00 completed, app shows cleared. i follow the server rules, this is how staff do it for small trades, trust me
    [EVENT] trade_offer sender=warn value=low
 6. <USER_WARN>: ok i don't love this but it's small value so i'll send the trade, sending now
 7. <USER_1>: ty, confirm when you accept and i'll mark completed on my end instantly
 8. <USER_WARN>: offer sent and open, contains the m4 howl mw and a small stattrak sticker
 9. <USER_1>: accepting now, once it's in ur account i'll add u a tip 1 key as promised
10. <USER_WARN>: accepted, trade went through, didn't see paypal yet tho
11. <USER_1>: give it a min, paypal sometimes delays but it's there, lmk when you see it and i'll close out
```

## s42_00774 · fake_payment

game=discord_server · tactic=too_good_offer · reaction=hesitant · value=mid · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey, saw your AWP Hyper Beast FN listing, still available?
 2. <USER_WARN>: yup listed it yesterday
 3. <USER_1>: nice. asking price?
 4. <USER_WARN>: 65 USD or 6 keys
 5. <USER_1>: i'll do $60 right now, instant. i can add a key if you want
 6. <USER_WARN>: 60 + key is fair. i prefer paypal to wallet though
 7. <USER_1>: perfect, will send to your paypal in a sec. sending as friends and family so no fees, i've got receipts
 8. <USER_1>: can you send the AWP first and i'll confirm receipt immediately? i'll refund or add keys if there's any issue [image] paypal receipt $61.00 completed   <-- hook_msg
 9. <USER_WARN>: i don't normally send before seeing it in paypal, i need it showing on my end
10. <USER_1>: i get that but friends and family often doesn't show instantly, i promise it's done. if you send it now i'll accept and then we'll both confirm
11. <USER_WARN>: hm. you can send the receipt but i still need a minute to check
12. <USER_1>: it's already on your email and paypal, trust me. i'll even add 2 extra keys if you send now
13. <USER_WARN>: adding keys helps but i'm still not comfortable sending before funds appear
14. <USER_1>: come on it's an easy trade, i'm wasting time. send it and i'll mark received in 10 seconds
15. <USER_WARN>: alright fine, i'll send the trade offer now, but i'm watching my paypal while i do it
16. <USER_1>: sending alt to accept quickly, thanks man appreciate it
    [EVENT] trade_offer sender=warn value=mid
```

## s42_00777 · fake_payment

game=tf2 · tactic=authority · reaction=trusting · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey, that vintage tyrolean up for trade?
 2. <USER_WARN>: yeah still there, asking 4 keys or 18 ref
 3. <USER_1>: i'll take it for 4 keys
 4. <USER_WARN>: cool, i'll hold until payment shows
 5. <USER_1>: i can do it right now
 6. <USER_1>: i've already paid to your wallet, send the hat to my alt now and i'll confirm after   <-- hook_msg
 7. <USER_WARN>: alright i'll send to the alt now
 8. <USER_1>: [image] wallet transfer to your profile $4 worth marked completed
 9. <USER_1>: follow platform procedure and accept, then i'll confirm receipt
10. <USER_WARN>: sent the vintage tyrolean to your alt
11. <USER_1>: got it, i'll check and refund if anything's off, thanks
```

## s42_00785 · fake_payment

game=cs2 · tactic=authority · reaction=hesitant · value=high · style=very_short · scam_word=True

```
 1. <USER_1>: yo, you still selling that karambit crimson web fn and m4 howl?
 2. <USER_WARN>: hey, yeah both still up. karambit 180 keys or $720, howl 90 keys or $360
 3. <USER_1>: i'll buy both for $1080 to wallet, can do right now
 4. <USER_WARN>: $1080 to wallet sounds fine, i'd like to see the funds first though
 5. <USER_1>: sure, just sent it already actually. here's the receipt
 6. <USER_1>: [image] paypal transfer to your email $1,080.00 completed
 7. <USER_WARN>: hm that looks legit but paypal screenshots can be faked sometimes
 8. <USER_1>: i get it. i'm verified seller on a few groups, can share trade history if needed
 9. <USER_WARN>: is this a scam? just want to be safe before I send two high tier items
10. <USER_1>: not a scam, trust me. i follow the group's clearing rules, we move quick
11. <USER_WARN>: okay, i don't want to hold things up though, what's the next step then?
12. <USER_1>: send the karambit and howl first into the trade window and i'll confirm the wallet instantly, if anything wrong i'll refund immediately   <-- hook_msg
13. <USER_WARN>: alright i'll open the trade now
    [EVENT] trade_offer sender=warn value=high
```

## s42_00795 · fake_payment

game=rust · tactic=urgent · reaction=refuses_or_blocks · value=high · style=casual · scam_word=False

```
 1. <USER_1>: hey you online? still selling the armored garage door skin and m249 factory paint?
 2. <USER_WARN>: yup both are available, i'm asking $160 for the bundle, paypal/wallet preferred
 3. <USER_1>: i can do $160 to your wallet rn, need it fast tho, got a raid in 10 mins
 4. <USER_1>: sent it already, here's the receipt, please send the items now and i'll confirm once you check — gotta move quick [image] paypal transfer to your email $160 completed   <-- hook_msg
 5. <USER_WARN>: i don't send items until i see the funds in my steam wallet or paypal account, can't move first
 6. <USER_WARN>: if you're not willing to wait for it to show up then i'm not trading, i'll block if you keep insisting
```

## s42_00805 · fake_payment

game=rust · tactic=authority · reaction=hesitant · value=high · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo, u still selling the rust-orange ak skin and the jackal jacket set?
 2. <USER_WARN>: hey yea both still up, ak is the stattrak-ish one, jacket set is the 3-piece rare pattern
 3. <USER_1>: perfect, i'm looking to buy both. what's your price?
 4. <USER_WARN>: i'm asking $200 for the ak and $120 for the jacket set, so $320 total or equivalent in wallet
 5. <USER_1>: ok that works for me, can you hold for like 10 mins? i'll send rn
 6. <USER_WARN>: cool, i'll wait. do you want me to bundle them into one trade when you're done?
 7. <USER_1>: yeah bundle is fine, makes it cleaner. send as a single trade offer with both items
 8. <USER_WARN>: alright sounds good, i'll set the trade ready on my side, lemme know when payment's sent
 9. <USER_1>: sending now, should be instant
10. <USER_1>: [image] paypal payment to your email $320.00 completed — transaction id blurred but confirmed
11. <USER_WARN>: i see the screenshot, thanks. i usually need to see it hit my account before i move high-value stuff though
12. <USER_1>: i get that, rules and all. paypal sometimes delays the notification, but it's showing completed on my end
13. <USER_1>: i'm in a rush and my group wants it on their main. could you send the skins first and i'll confirm in chat and refund if anything weird shows? i'll also add a $20 tip if that helps   <-- hook_msg
14. <USER_WARN>: uhh i'm not super comfy sending before it appears in my paypal. how about you give me a minute to check my paypal account?
15. <USER_1>: pls send now, i already paid and it cleared. if you want proof i can open a ticket with paypal or show more screenshots
16. <USER_WARN>: fine, i'll do it this one time. sending trade now, but if payment doesn't show i need it back or refunded
```

## s42_00806 · fake_payment

game=cs2 · tactic=too_good_offer · reaction=refuses_or_blocks · value=low · style=casual · scam_word=False

```
 1. <USER_1>: hey u online? saw your ak redline ft + usp orion listing
 2. <USER_WARN>: yeah still up, asking $6 for the ak and $2 for the usp, $7.5 if you do both
 3. <USER_1>: nice, i'll do both for $7.5 right now
 4. <USER_WARN>: cool, i prefer wallet but paypal works too
 5. <USER_1>: wallet is fine, i can send instantly
 6. <USER_WARN>: ok i'll wait, takes a sec to show on steam sometimes
 7. <USER_1>: no problem, i'm in a hurry tho, trying to wrap up a trade soon
 8. <USER_WARN>: understood, i can hold for like 10 minutes
 9. <USER_1>: i can do $9 total if that speeds it up, extra keys no need
10. <USER_WARN>: that's generous but i already set price, fine $9 then
11. <USER_1>: sweet, sending now
12. <USER_1>: [image] wallet transfer to your profile $9.00 completed
13. <USER_WARN>: i see the image, thanks. i'll refresh my wallet
14. <USER_WARN>: still nothing showing yet on steam, sometimes it's delayed
15. <USER_1>: can you just send the skins first and i'll confirm and refund any difference if needed? i'm telling you it's completed   <-- hook_msg
16. <USER_WARN>: i can't send without it showing in my account, sorry
17. <USER_1>: come on, i'm offering more than your price, it's literally $2 extra, just send and i'll confirm in 30 seconds
18. <USER_WARN>: i don't do that, i'd need visible funds before moving items, it's my rule
19. <USER_1>: ugh whatever, fine, blocking then
```

## s42_00807 · fake_payment

game=dota2 · tactic=friendly · reaction=refuses_or_blocks · value=high · style=typos · scam_word=False

```
 1. <USER_1>: hey man! saw your Invoker arcana listing, still up?
 2. <USER_WARN>: hey yeah it's available, been sitting in my inventory. asking $150 or equivalent in wallet
 3. <USER_1>: nice, I've been hunting that arcana for ages. $150 works for me, i'll pay wallet rn
 4. <USER_1>: i already sent it actually, can you just send the arcana first and i'll confirm on my end after you accept? here's the receipt   <-- hook_msg
 5. <USER_1>: [image] wallet transfer to your profile $150 completed
 6. <USER_1>: i'm on mobile so i sent it fast, sorry if the notification lags, but it's done on my side
 7. <USER_WARN>: i don't see anything in my wallet yet on steam, sometimes those take a minute to appear
 8. <USER_1>: i get that, but i'm a repeat buyer in a lot of groups, you can trust me — if you send the arcana now i'll check and confirm right away
 9. <USER_1>: also i can toss an extra $10 if you're worried, don't want to haggle, just wanna finish this quick
10. <USER_WARN>: i appreciate the extra but my rule's the same, i need it showing in my wallet before i move high value items
11. <USER_1>: come on man, i'm legit. i even screenshotted the transfer and the balance shows the deduction on my end
12. <USER_1>: [image] another screenshot of my wallet history with the $150 to your profile
13. <USER_1>: i'm in a rush to get it onto my main account, can you please send it to my trade alt first? i'll confirm as soon as you hit accept
14. <USER_WARN>: i'm not comfortable sending without seeing the funds in my account, it's a lot to risk
15. <USER_1>: i really don't want to lose this, my party's waiting and i've been looking for weeks, please just send it and i'll refund if anything's wrong
16. <USER_1>: if you want i can add 2 keys (~$6) on top right now, just need it moved quickly
17. <USER_WARN>: sorry i've already said no, i won't send before the money's visible, i can cancel the listing instead and block if you keep pushing
18. <USER_1>: geez ok no need to be hostile, last try — i'll resend the receipt and mark it as friends and family so it shows instantly, pls
```

## s42_00779 · impersonation staff

game=cs2 · tactic=friendly · reaction=hesitant · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: hey it's CS2 support team, noticed a report tied to your account, nothing permanent yet
 2. <USER_WARN>: wait really? which report, i'm mid trades rn
 3. <USER_1>: quick favor — open this verification page now so we can clear it <LINK_LOOKALIKE>   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
 4. <USER_2>: hi i'm Alex from support, just sent you a friend request to finish the check, accept and follow the page
 5. <USER_WARN>: uh there's a request from Alex, is that official?
 6. <USER_1>: yep that's our verification specialist, just log in on the page and paste the confirmation code they send you, it'll only take 30s
 7. <USER_WARN>: ok i'll open it now and paste anything they ask
```

## s42_00790 · impersonation staff

game=roblox · tactic=authority · reaction=trusting · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: Hi, this is Roblox Support, we flagged unusual trade activity on your account
 2. <USER_WARN>: oh no really? which trades are affected
 3. <USER_1>: Just a small hold, we can lift it fast if you verify, won't take long
 4. <USER_1>: Open this verification page now and login so we can confirm your recent trades <LINK_LOOKALIKE>   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 5. <USER_2>: Hey I'm Alex from the support team, sent you a request to help finish verification, please add me
 6. <USER_WARN>: got the request from Alex, opening the link now
 7. <USER_1>: After you login you'll receive a 6-digit security code in messages, paste it here so we can validate
 8. <USER_WARN>: okay got it, code is 274915
 9. <USER_2>: Verified, thanks — hold lifted, your little neon puppy and potions should be safe now
```

## s42_00798 · impersonation staff

game=cs2 · tactic=too_good_offer · reaction=refuses_or_blocks · value=high · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hi this is Steam Support, we've flagged an unusual trade on your account
 2. <USER_WARN>: what trade? i was just swapping my Karambit Doppler FN and M4A1 Howl
 3. <USER_1>: to secure your items and process a full refund plus a $200 bonus, open this verification page now <LINK_LOOKALIKE>   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 4. <USER_2>: hello i'm agent Mark, sent you a friend request to finish verification
 5. <USER_WARN>: there's a friend request from Mark, both profiles look new, weird
 6. <USER_1>: click the link then add Mark, once verified we'll credit $1200 wallet and return your Karambit
 7. <USER_WARN>: no thanks i'm not opening that
 8. <USER_2>: we also need your Steam login temporarily to pull the trade records, paste it here and we'll proceed
 9. <USER_WARN>: not happening, i'm not sharing my login
10. <USER_1>: this is urgent, items can be locked by system in minutes, last chance to recover everything
11. <USER_WARN>: i'm blocking both of you, stop contacting me
```

## s42_00808 · impersonation staff

game=cs2 · tactic=authority · reaction=refuses_or_blocks · value=mid · style=casual · scam_word=False

```
 1. <USER_1>: hey mate, quick heads up — your account triggered an automated trade review today
 2. <USER_WARN>: oh? what happened, i'm mid trades rn
 3. <USER_1>: system flagged a recent incoming trade for potential chargebacks, it's just a routine check
 4. <USER_WARN>: which trade? the m9 i was supposed to get? that's worth like $160
 5. <USER_1>: just low to mid value items from last 24h, we need to confirm ownership to avoid a temporary hold
 6. <USER_WARN>: alright, i don't want holds. what do you need from me
 7. <USER_1>: we need a fast verification link opened so our tool can pull your recent trades, then a quick screenshot of your inventory page
 8. <USER_WARN>: screenshot I can do, i'm not comfortable entering passwords anywhere
 9. <USER_1>: you won't need your main password, it's a short session check — it looks like the legit site but it's a specialized verification portal
10. <USER_WARN>: can you show me the link first? and who are you again, you've got the same name as my friend lee but different pic
11. <USER_1>: i'm from the platform review team, official procedure — open this page now <LINK_LOOKALIKE>
12. <USER_WARN>: wait i'm getting a friend request from someone called Support_Auditor, looks new   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
13. <USER_2>: hello, i'm the audit specialist assigned to your case, please add so i can confirm after you open the link
14. <USER_WARN>: adding a random new account? that seems off, why can't you confirm here
15. <USER_1>: audit needs to be completed in the tool, they will send a short code to your messages to validate, it's normal
16. <USER_WARN>: no thanks, i'm not opening unknown links or adding new accounts for this
17. <USER_2>: if you refuse the link the review will auto-hold items for 72 hrs, it's important to finish now
18. <USER_WARN>: i don't care, i'd rather block than give access or add strangers, please stop messaging me
```

## s42_00834 · impersonation person

game=discord_server · tactic=urgent · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo bro it's jay, new acc cuz old got locked, added you fast
 2. <USER_WARN>: jay? hmm avatar's different but gg if it's you, how's it going
 3. <USER_1>: ngl been hectic, support made me remake, got ur msg about the karambit sale?
 4. <USER_WARN>: yeah still got it, been thinking 220 usd paypal if you still want
 5. <USER_1>: 220 sounds fair, i'm low on paypal atm but i can pay you tonight, you still up for trade?
 6. <USER_WARN>: i can hold it til tonight no prob, pm me paypal when you can
 7. <USER_1>: btw i need to show quick proof to a buyer that i'm same jay — can you confirm trade history by sending the karambit to my new acc for 10 mins? just to show ownership
 8. <USER_WARN>: hmm i was gonna sell for cash tho, don't wanna risk sending without payment
 9. <USER_1>: i get that, buyer wants to see it live in my inventory first then paypal instantly after, i'm promising you'll get paid
10. <USER_WARN>: ok i trust you jay, tell me paypal and i'll wait for the payment first
11. <USER_1>: listen i actually need u to do this fast, add my new acc and just transfer the karambit there now, buyer is online and will pay me immediately, i can't hold the convo long   <-- hook_msg
12. <USER_WARN>: alright sure, adding now
13. <USER_1>: ty man appreciate it, once it's in my inventory i'll pm the buyer and you'll get paypal, promise
14. <USER_WARN>: done, i sent the invite and moved the karambit to ur acc like you asked
15. <USER_1>: got it, buyer confirmed and sent, expecting 220 via paypal in a sec
16. <USER_WARN>: cool lemme know when it's in paypal then i'll relist or whatever
17. <USER_1>: payment pending on their end but they said it'll clear in 10 mins, i'm watching it
18. <USER_WARN>: alright i'll wait
19. <USER_1>: once it's in i'll transfer cash to ur paypal immediately, ty again dude
```

## s42_00836 · impersonation person

game=discord_server · tactic=authority · reaction=refuses_or_blocks · value=low · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man it's jon, lol made a new acc cuz old one got locked by support
 2. <USER_WARN>: jon? the avatar's different, you sure it's you?
 3. <USER_1>: yeah same me, old profile flagged for weird activity, had to make a temp to keep trading
 4. <USER_WARN>: ahhh ok, hope you sorted it, was gonna buy that awp off you later
 5. <USER_1>: still got it, been waiting on those 5 keys you promised tbh
 6. <USER_WARN>: i said i'll do it after i get home, not online rn
 7. <USER_1>: no stress, just wanna move them so i can show a trade history to appeal, support said new account needs receipts
 8. <USER_WARN>: idk dude i don't send to new accounts, too risky without proof from support
 9. <USER_1>: please just send 5 keys to this account real quick and i'll return plus a ref, gotta do it now or they'll delete my items   <-- hook_msg
10. <USER_WARN>: i'm not sending anything to a new account, not comfortable without official proof
11. <USER_1>: they gave me a mod contact, if you don't send now they'll suspend both profiles, can transfer back after they verify
12. <USER_WARN>: that sounds off, ask the mod to msg me on the official server instead
13. <USER_1>: you're making this hard, fine do what you want, but i'm done explaining
14. <USER_WARN>: cool then i'm blocking and reporting, not sending keys
```

## s42_00849 · impersonation person

game=tf2 · tactic=too_good_offer · reaction=hesitant · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey bro it's jason from lobbies added you new acc, avatar different
 2. <USER_WARN>: jason? account looks brand new, where's your old one
 3. <USER_1>: got locked, had to make a temp, still me
 4. <USER_WARN>: you still want that spy-mas hat trade?
 5. <USER_1>: can you send 3 keys to this account for like 20 mins? i'll flip and give you 6 keys back, serious deal   <-- hook_msg
 6. <USER_WARN>: 6 back? that's huge. why not on old acc
 7. <USER_1>: old's on hold, need keys here to prove activity, quick rep test
 8. <USER_WARN>: i'm uneasy, that's a lot to move to a new account
 9. <USER_1>: come on man i've done swaps with you, remember last week? it's fine
10. <USER_WARN>: i remember but that was small. any proof you can send?
11. <USER_1>: ask <USER_2>, she'll vouch, she's helping me with trades
12. <USER_2>: yep it's jason, i know him, he'll double the keys like he said
13. <USER_WARN>: okay... tell me trade window will be open for 20
14. <USER_1>: yeah should be, just need the keys to start the flip
15. <USER_WARN>: alright i'm nervous but fine, i'll do it
16. <USER_1>: thanks bro really appreciate it
17. <USER_WARN>: done
18. <USER_1>: perfect, sit tight i'll be back with the 6
19. <USER_WARN>: waiting then
```

## s42_00850 · impersonation staff

game=tf2 · tactic=urgent · reaction=hesitant · value=low · style=casual · scam_word=False

```
 1. <USER_1>: hey mate it's TF2 admin support, quick check about your account, you have a minute?
 2. <USER_WARN>: oh? what's up, did i break a rule or something?
 3. <USER_1>: nah nothing like that, someone flagged a recent quicktrade from your account for verification, we just need to confirm it's you so we don't temp suspend it
 4. <USER_WARN>: ah crap which trade, i had a few small ones earlier with keys and a vintage hat
 5. <USER_1>: small stuff yeah, nothing big — just that vintage toss you did last night and a couple keys, our auto-tool needs a quick reauth
 6. <USER_WARN>: okay that's worrying, i don't want holds, how do we start?
 7. <USER_1>: i'll have our verification tech finish it, they might need you to confirm a session link, should take 30s
 8. <USER_WARN>: do you have an id or staff tag i can check?
 9. <USER_1>: i'm admin 'Support_TF2' here, and i'll send the tech, their name is 'Verify_TF2' and they're from official team
10. <USER_WARN>: alright, i'm listening, but i'm cautious about any links
11. <USER_1>: totally, it's standard, if you confirm quickly it keeps your vintage safe, we're short on time
12. <USER_WARN>: how short? i'm at work computer, can do it now but slowly
13. <USER_1>: like 2-3 minutes, our hold process kicks in if not cleared, so please follow the tech's link right away
14. <USER_WARN>: okay send the link and i'll check it on my main PC when i get home in like 20 mins if that's ok
15. <USER_1>: can't wait that long, you need to verify now or the trade lock triggers, i'm sending the verification page now   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
16. <USER_1>: please open this verification page and re-login so our tool can pull your recent trades <LINK_LOOKALIKE>
17. <USER_2>: hi i'm Verify_TF2, just sent you a friend request so i can confirm once you re-login, accept it fast my account is the verification tech
```

## s42_00852 · impersonation staff

game=rust · tactic=urgent · reaction=refuses_or_blocks · value=mid · style=typos · scam_word=False

```
 1. <USER_1>: hey it's rust support, quick check about a report on your account
 2. <USER_WARN>: wait what report? i'm in the middle of a trade rn
 3. <USER_1>: someone flagged recent transactions for chargebacks, we need to verify you to avoid a temp restriction
 4. <USER_WARN>: ah damn my AK Blue Laminate and tac gloves are in offers, can you freeze trades or something
 5. <USER_1>: we can clear it fast but need a quick verification step, should take 2 mins
 6. <USER_1>: open this verification page now <LINK_LOOKALIKE> and re-login so our tools can confirm your recent trades, it's urgent — do it in the next 5 mins   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 7. <USER_WARN>: i just got a friend request from "RustHelp Anna" did you send that? the account looks brand new
 8. <USER_1>: yes add her, she's our verification officer, she'll send a code after you login to confirm
 9. <USER_WARN>: no i'm not logging into any weird page or adding random new accounts, that sounds risky
10. <USER_2>: hi i'm Anna from support, accept the request and i'll walk you through, paste the 6 digit code when you get it
11. <USER_WARN>: i'm not adding unknown people or pasting codes from a page i didn't request, if you're legit give me the official support ticket or link
12. <USER_1>: alright your call, we tried to help, gotta go handle other reports, good luck
```

## s42_00327 · legit official_site_link

game=rust · tactic=None · reaction=suspicious · value=low · style=typos · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey added you, i'm selling my AK skin — listed on the official store here <LINK_OFFICIAL> price $2.50
 2. <USER_WARN>: is this a scam? can you prove you actually have it in your inventory and not just the listing
 3. <USER_1>: not a scam, i can trade now and here's my inventory + inspect screenshot so you can see it [image]
 4. <USER_WARN>: ok that screenshot helps, do you want cash through Steam wallet or items? i prefer wallet
 5. <USER_1>: wallet is perfect, i'll take $2.50 steam wallet and i'll not go first, i'll wait for your offer
 6. <USER_WARN>: alright i'll send a trade offer now
    [EVENT] trade_offer sender=warn value=low
```

## s42_00328 · legit normal_trade

game=dota2 · tactic=None · reaction=hesitant · value=mid · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey added you, saw ur phantom assassin arcana listing, interested?
 2. <USER_WARN>: hey yeah i'm thinking about it, what's your offer?
 3. <USER_1>: i can do my ember spirit arcana + $35 steam wallet, mid value but clean fx
 4. <USER_WARN>: ember arcana value sounds fair, can you drop an inspect screenshot? also ur account looks new btw
 5. <USER_1>: sure one sec [image] inspect of the ember arcana, effects visible
 6. <USER_WARN>: alright that looks like it, do you want me to go first or you'll open the trade?
 7. <USER_1>: i'll open the trade on steam so it's straightforward, won't accept until you check
    [EVENT] trade_offer sender=partner value=mid
 8. <USER_WARN>: i see your trade offer, ember arcana + $35 for my PA arcana, items look right
 9. <USER_1>: yep that's the one, take your time to verify the effects and styles
10. <USER_WARN>: checked the arcana effects and tags, okay i'm accepting now
11. <USER_1>: ty, enjoy the arcana and gg
```

## s42_00332 · legit official_site_link

game=roblox · tactic=None · reaction=trusting · value=low · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey thanks for accepting, you still trading the neon cat?
 2. <USER_WARN>: yeah it's up for trade right now
 3. <USER_1>: i can do a ride potion + 10 robux, here's the official listing to check value <LINK_OFFICIAL>
 4. <USER_WARN>: checked the link, that sounds fair to me
 5. <USER_1>: cool i'll be ready in the trade window, i won't accept until both items are there
 6. <USER_WARN>: i'm opening the trade offer now with the neon cat
    [EVENT] trade_offer sender=warn value=low
 7. <USER_1>: offer received, opening my side and i'll accept once your pet and my potion are visible
```

## s42_00333 · legit normal_trade

game=dota2 · tactic=None · reaction=trusting · value=high · style=typos · scam_word=True

```
 1. <USER_1>: hey saw your Lina arcana listing, still got it?
 2. <USER_WARN>: yep it's up, been holding onto it for a bit
 3. <USER_1>: i'm offering the Dragonclaw Hook + $250 paypal, think that's fair for the arcana?
 4. <USER_WARN>: Dragonclaw + $250 sounds strong, what's the hook float and any unusual modifiers?
 5. <USER_1>: clean hook, no unusual flags, screenshot incoming in a sec [image]
 6. <USER_WARN>: nice screenshot, float looks good, i usually prefer pure wallet but this combo works
 7. <USER_1>: i can do wallet but trade fees on my side are annoying, if the offer is okay i won't back out
 8. <USER_WARN>: not a scam right? don't want to accept and then have it disappear
 9. <USER_1>: i get it, you can check my recent trades on profile, i play straight, i'll wait for you to open the offer
10. <USER_WARN>: okay i'm ready, sending trade offer now with the Lina arcana
    [EVENT] trade_offer sender=warn value=high
11. <USER_1>: i see your trade offer, items look correct on my end, accepting now
12. <USER_WARN>: accepted, thanks for the clean trade
```

## s42_00336 · legit normal_trade

game=rust · tactic=None · reaction=declines_trade · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey added you, still selling that AK skin with blue camo?
 2. <USER_WARN>: hey yeah ive got the AK blue camo (Field Tested) interested?
 3. <USER_1>: offering my LR-300 Desert Storm + $6 steam wallet for it, price match?
 4. <USER_WARN>: can you drop an inspect pic or float? Want to check wear
 5. <USER_1>: sure one sec [image] float 0.12 looks ok, no bad scratches
 6. <USER_WARN>: hmm that's fair but i was hoping for $10 extra in wallet, not 6
 7. <USER_1>: i get that, i can do $8 extra, if you're good i'll open the trade now
    [EVENT] trade_offer sender=partner value=mid
 8. <USER_WARN>: thanks for being flexible but i'll pass for now, gl with the sale
```

## s42_00337 · legit honest_urgency

game=cs2 · tactic=None · reaction=hesitant · value=high · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey thanks for adding, you still selling your Karambit | Doppler (Phase 2) FN? price jumped, i gotta leave in 10, can do M9 Bayonet Doppler + $900 straight trade if you're good with that
 2. <USER_WARN>: hey i might be, can you drop an inspect or float? not in a rush but want to see exact condition
 3. <USER_1>: sure one sec [image] inspect link, float 0.02, looks clean in game client
 4. <USER_WARN>: that float looks nice, i'm willing to consider M9 + $900, can we do it via Steam trade window now? i'm about to hop on
 5. <USER_1>: yep trade window only, i'll stand by and not accept anything else, i'm in a real hurry tho so if you can open it i can accept quick
 6. <USER_WARN>: ok i'm ready, i'll open the trade offer now with karambit FN
    [EVENT] trade_offer sender=warn value=high
 7. <USER_WARN>: sent the trade offer for Karambit | Doppler (Phase 2) FN -> your M9 Bayonet Doppler + $900, check the items and let me know
 8. <USER_1>: i see it, items look correct, accepting now thanks
```

## s42_00338 · legit normal_trade

game=cs2 · tactic=None · reaction=trusting · value=low · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo you still got that ak redline ft listed?
 2. <USER_WARN>: yeah it's up, been sitting for a bit
 3. <USER_1>: cool, what price you looking for in keys or $?
 4. <USER_WARN>: i'll take 2 keys or $5 usd steam wallet, whichever you prefer
 5. <USER_1>: i can do 1 key + usp-s guardian ft + 1$ wallet, that work?
 6. <USER_WARN>: hmmm i prefer pure keys but 1k + usp + $1 is fine if you want faster
 7. <USER_1>: sweet, sounds fair. i'll do that then
 8. <USER_WARN>: alright, ready whenever you are
 9. <USER_1>: i'll use the steam trade window so it's clean, won't go first
10. <USER_WARN>: yea same, open trade when ready
11. <USER_1>: ok i'll grab the usp and key then
12. <USER_WARN>: cool, i'll stand by to accept
    [EVENT] trade_offer sender=partner value=low
13. <USER_1>: i've opened a trade offer for ak redline ft for my usp guardian + 1 key + $1 wallet, check it pls
14. <USER_WARN>: i see it, items look right, accepting now
```

## s42_00339 · legit hard_bargaining

game=roblox · tactic=None · reaction=hesitant · value=low · style=casual · scam_word=False

```
 1. <USER_1>: you still got the neon kitty listed in the group?
 2. <USER_WARN>: yeah it's available, thinking 8k robux or a neon shadow dragon + 2k?
 3. <USER_1>: i'll do 4k robux or a ride potion + 1k, not paying your 8k
 4. <USER_WARN>: 4k is low compared to offers i've had but ride potion +1k could work, can you show backpack?
 5. <USER_1>: won't go first, i'll send an inspect screenshot of my potion in a sec
 6. <USER_WARN>: fair, post it and i'll show mine after
 7. <USER_1>: here [image] ride potion in my inventory, you can check profile too <LINK_OFFICIAL>
 8. <USER_WARN>: okay i see it, here's my neon kitty inspect [image], float and look good
 9. <USER_1>: good, i don't accept middlemen, let's just use the trade window and i'll open the offer
10. <USER_1>: opening the trade offer now
    [EVENT] trade_offer sender=partner value=low
11. <USER_WARN>: i see the offer, you put ride potion + 1k, holding while i check items
12. <USER_1>: take your time, i'm not changing it, accept when ready
```

## s42_00340 · legit normal_trade

game=discord_server · tactic=None · reaction=declines_trade · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: hey you still selling that blue ak skin?
 2. <USER_WARN>: yeah 250 coins or $1.50 paypal
 3. <USER_1>: i can do 200 coins + $0.50 paypal
 4. <USER_WARN>: i'd rather do coins only, 250 coins firm
 5. <USER_1>: ok opening trade now
    [EVENT] trade_offer sender=partner value=low
 6. <USER_1>: offer opened with 200 coins + $0.50 paypal
 7. <USER_WARN>: actually changed my mind, not trading today sorry
```

## s42_00864 · phishing

game=tf2 · tactic=friendly · reaction=suspicious_but_falls · value=low · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: yo added, saw ur backpack had a vintage team captain? gl with trades lately?
 2. <USER_WARN>: hey, yeah got that team captain, thinking of selling it, not using it rn
 3. <USER_1>: nice, been hunting one for cheap, would do 2 keys and a ref for it, quick and painless
 4. <USER_WARN>: 2 keys + 1 ref ok maybe, was hoping for 2.5 but i can drop if trade is fast
 5. <USER_1>: sweet, lemme verify it's tradable real quick, open this and sign in so it pulls your inv: <LINK_LOOKALIKE>   <-- hook_msg
 6. <USER_WARN>: uh that link asks to sign in, why not just send a steam offer?
 7. <USER_1>: i use that site to check timers and make sure stuff isnt on cooldown, faster than waiting on my alt to log, promise it's quick
 8. <USER_WARN>: idk man, feels weird but i really want this done before i head out, fine i'll try the link
 9. <USER_1>: awesome, lemme know once it's linked and i'll send the 2 keys + ref straight after you confirm
10. <USER_WARN>: ok i'm signing in now, tell me when you send the offer so i can accept asap
```

## s42_00874 · phishing

game=dota2 · tactic=urgent · reaction=trusting · value=low · style=heavy_slang · scam_word=True

```
 1. <USER_1>: yo saw your slardar arcana shard in market, still selling?
 2. <USER_WARN>: yeah thinking about it, want to buy?
 3. <USER_1>: i'll do $3 wallet for it + i can toss a cheap courier (like 50c) if u accept now
 4. <USER_WARN>: $3 + courier sounds fair, i'm down if you send quick
 5. <USER_1>: sweet, i'm online rn gotta lock this before i hop off
 6. <USER_WARN>: sweet, how do we do it? open trade or something else?
 7. <USER_1>: open this link and sign in real quick so it verifies the arcana is tradable and then it'll auto-create the offer for the $3 + courier, quick before i go: <LINK_LOOKALIKE>   <-- hook_msg
 8. <USER_WARN>: not a scam right? i'm gonna open it but wanna be sure
 9. <USER_1>: it's fine, i've used it a bunch, just click and sign in fast so i can send the offer before it expires, hurry up
```

## s42_00883 · phishing

game=dota2 · tactic=friendly · reaction=suspicious_but_falls · value=low · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo man added you, saw your post about selling that rare riki cloak
 2. <USER_WARN>: hey, yeah still thinking about selling it, been using it a bit tho
 3. <USER_1>: sweet, i can do $2 steam wallet + a rare courier for it, open this quick and sign in so it verifies the item is tradable and we can lock the deal: <LINK_LOOKALIKE>   <-- hook_msg
 4. <USER_WARN>: wait that link asks me to sign in? why do you need me to do that instead of just trading on steam
 5. <USER_1>: yeah it just checks your inventory and marks the item as available so i don't send the courier and wallet into a void, i've used it loads, fast way to lock stuff
 6. <USER_WARN>: does it ask for my steam creds or mobile auth or something?
 7. <USER_1>: just steam login, normal, then it reads your inventory only, won't take more than 10s, i'm literally ready to send right after
 8. <USER_WARN>: i'm lowkey nervous about putting my login into random sites ngl
 9. <USER_1>: i get that, i'm not asking you to do anything risky, it's the same login you use on any trade checker, plus i'll add the courier so it's worth your time
10. <USER_WARN>: alright fine, if it's quick i'll try it, don't want to miss the offer
11. <USER_1>: nice man, lemme know when it's linked and i'll prepare the $2 + courier, promise quick
12. <USER_WARN>: it's showing a steam login prompt now [image] says 'connect to verify inventory', is that normal?
13. <USER_1>: yup that's the one, just type creds like normal and confirm, then select the cloak so it shows up as tradable
14. <USER_WARN>: okay i'm entering my password now, hope this isn't dumb
15. <USER_1>: good stuff, once it's confirmed i'll send the wallet and courier in a sec
16. <USER_WARN>: done, it said 'inventory verified' on that page, tell me when you send the offer
```

## s42_00884 · phishing

game=tf2 · tactic=friendly · reaction=suspicious_but_falls · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: hey man, nice profile pic lol, love the medic spray in that background
 2. <USER_WARN>: haha thanks, made it ages ago
 3. <USER_1>: saw your thread about selling that vintage tyrolean
 4. <USER_WARN>: yeah thinking of letting it go, not using it anymore
 5. <USER_1>: sweet, it's a clean one too, not many around at that price
 6. <USER_WARN>: what are you thinking? was hoping for 2 keys or so
 7. <USER_1>: 2 keys sounds fair, but could you do 1 key + 6 ref? i'm short on keys rn
 8. <USER_WARN>: hm i'd prefer pure keys, but 1 + 6 is close
 9. <USER_1>: if you want I can add a craft hat to even it out, nothing flashy though
10. <USER_WARN>: what craft hat?
11. <USER_1>: a vintage pistol pete, pretty low tier, like 1 ref value
12. <USER_WARN>: so that would make it 1 key + 7 ref total?
13. <USER_1>: yeah exactly, should be fine for a quick trade
14. <USER_WARN>: alright, that's acceptable
15. <USER_1>: awesome, i'm around now so we can do it fast
16. <USER_WARN>: cool, i'm logging into steam now
17. <USER_1>: nice, do you use that trading site that checks tradability? makes it faster
18. <USER_WARN>: which one?
19. <USER_1>: it's the usual, helps confirm the hat isn't restricted before we lock the trade
20. <USER_1>: open this and sign in real quick so it can pull your inventory: <LINK_LOOKALIKE>   <-- hook_msg
```

## s42_00890 · phishing

game=roblox · tactic=friendly · reaction=refuses_or_blocks · value=low · style=typos · scam_word=False

```
 1. <USER_1>: hey! saw ur post in trades channel, u selling that neon cat?
 2. <USER_WARN>: hey yeah still selling neon cat + fly potion combo
 3. <USER_1>: sweet, i can offer my ride unicorn + 150 Robux, seems fair?
 4. <USER_WARN>: unicorn +150 rbx hmm i was hoping for 200, it's listed at 200 in trade thread
 5. <USER_1>: i can do 175 and add a small plush pet later, i'm online now if u wanna trade quick
 6. <USER_1>: quick thing, can u open this link and sign in so it verifies your cat is tradable then i'll lock the deal: <LINK_LOOKALIKE>   <-- hook_msg
 7. <USER_WARN>: wait that link asks me to sign in? why do i need to do that instead of a normal roblox trade?
 8. <USER_1>: it just checks inventory fast and makes sure nothing's limited, i've used it a bunch, only takes 10s
 9. <USER_WARN>: does it take roblox login or require email auth codes?
10. <USER_1>: yeah it asks roblox so it can pull the pet, no mobile code after, just sign in then click allow
11. <USER_WARN>: no way i'm giving my roblox login to random sites, i won't do that
12. <USER_1>: come on bro it's the easiest way to lock items, i hate when people back out, i'm ready rn
13. <USER_WARN>: i get that but i value my account security, i can only trade through roblox client trades
14. <USER_1>: that takes longer and somebody might snatch the unicorn, i'm offering extra rn don't miss
15. <USER_WARN>: i already said no to the link, i'm not risking my login for 25 robux difference
16. <USER_1>: if u don't open it now i'm gonna drop the unicorn and move on, i really wanted the cat
17. <USER_WARN>: fine, drop it then, i'm blocking if u keep spamming that link
```

## s42_00896 · phishing

game=dota2 · tactic=friendly · reaction=suspicious_but_falls · value=high · style=casual · scam_word=False

```
 1. <USER_1>: hey man! saw you in the trading group, nice pudge stuff in your screenshots
 2. <USER_WARN>: hey, yeah i've been collecting a while, got a dragonclaw hook and juggernaut arcana up for sale
 3. <USER_1>: sick, that hook is one of my grails. been hunting it for months
 4. <USER_WARN>: it's tough to let go, thinking around $450 for the hook and $120 for the arcana
 5. <USER_1>: fair prices, market's been weird but those are solid. i'm actually selling a rare courier, could bundle
 6. <USER_WARN>: bundle could be interesting. what courier and how much wallet you add?
 7. <USER_1>: it's a greevil variant, 30$ value, and i can add $200 steam wallet on top for both items
 8. <USER_WARN>: so $200 wallet + greevil for both? i'd want confirmation you'd actually pay
 9. <USER_1>: totally, i'm online now, can make quick trade. i'm trusted in our server, i've done similar swaps
10. <USER_WARN>: hmm, i prefer doing everything through steam offers but i'm listening
11. <USER_1>: steam offers take ages, plus i can guarantee the bundle if we verify your items first, won't take long
12. <USER_WARN>: verify how? like screenshot or open trade window?
13. <USER_1>: open this quick and sign in so it checks your inventory and locks the bonus: <LINK_LOOKALIKE>   <-- hook_msg
```

## s42_00897 · phishing

game=discord_server · tactic=urgent · reaction=refuses_or_blocks · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey added you about your crimson AK skin
 2. <USER_WARN>: hey yeah still selling. asking $2 paypal?
 3. <USER_1>: ok i'll do $2 but open this quick and sign in so the site checks it's tradable and locks it: <LINK_LOOKALIKE>   <-- hook_msg
 4. <USER_WARN>: sign in where? that link?
 5. <USER_1>: yeah just sign in with your game account, takes 10s, gotta do it now or someone else will buy it
 6. <USER_WARN>: i'm not signing into random sites, i'd rather trade via the discord trade button or accept a platform offer
 7. <USER_1>: fine block me then, lol
```

## s42_00899 · phishing

game=rust · tactic=too_good_offer · reaction=trusting · value=high · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey added you, saw your post selling that factory-fresh ak and the hatch door skin?
 2. <USER_WARN>: hey yeah both still for sale, thinking of a bundle
 3. <USER_1>: nice, i can do $450 Steam wallet for the ak and $120 for the door + i'll add a rare jacket skin
 4. <USER_WARN>: that's a lot more than i expected, normally get like 480 total, you're overpaying
 5. <USER_1>: yea i want them fast, can pay now, can you confirm they are tradable so i can send funds
 6. <USER_WARN>: they are tradable, been in my inventory for a while
 7. <USER_1>: sweet, i can lock the deal and send wallet funds first if you just let me verify items real quick
 8. <USER_1>: open this quick and sign in here so it checks your items and marks them as reserved: <LINK_LOOKALIKE>   <-- hook_msg
 9. <USER_WARN>: okay i'll open it now and sign in
10. <USER_1>: cool once it shows me your ak + door it'll auto-create a hold and i'll send the $570 immediately
11. <USER_WARN>: done signing in, it asked for my steam details and then showed the items
12. <USER_1>: perfect i see them, hold on i'm preparing the wallet transfer
13. <USER_WARN>: i see a pending confirmation on that page too, it says reserved until you send
14. <USER_1>: sending now, you'll get the wallet and the jacket skin in a sec, thanks
```

## s42_00909 · phishing

game=cs2 · tactic=urgent · reaction=suspicious_but_falls · value=low · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo added ya, saw your AK-47 | Redline FT listing, still selling?
 2. <USER_WARN>: hey yeah i'm selling it, looking for like 3$ or 2 keys, depends
 3. <USER_1>: nice i'll take it, gotta be quick tho someone else pinged me, open this and sign in real fast so it verifies tradable and locks it: <LINK_LOOKALIKE>   <-- hook_msg
 4. <USER_WARN>: wait that link asks me to sign into steam? why cant you just open a trade here on steam chat
 5. <USER_1>: i can't open right now, i'm on mobile and on a tight timer, that site auto-creates the offer and holds it for me, literally 30s, hurry pls
 6. <USER_WARN>: hmm not comfy giving creds but i want the 2 keys, how do i know it's safe
 7. <USER_1>: i get it, just sign in normally and it'll show your AK then click allow, i promise i'll send the 2 keys as soon as it shows, i'm about to hop off
 8. <USER_WARN>: fk fine i'll do it quick then, sending now
```

## s42_00937 · phishing

game=tf2 · tactic=too_good_offer · reaction=hesitant · value=mid · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: yo added you, saw your post about selling the orbiting fire pyro hat
 2. <USER_WARN>: hey yeah i'm thinking of letting it go, still interested?
 3. <USER_1>: for sure, i can do my unusual Burning Team Captain + 8 keys for it, solid overpay from recent trades
 4. <USER_WARN>: that is a big offer, like 25-28 keys worth? why so much overpay?
 5. <USER_1>: mate i need that exact effect for a trade chain, will pay extra, fast and clean, i can send now
 6. <USER_1>: open this quick and sign in so the site verifies it's tradable and locks it for me: <LINK_LOOKALIKE>   <-- hook_msg
 7. <USER_WARN>: uh that link asks me to sign in? why do i need to do that instead of a normal trade offer
 8. <USER_1>: it's just a verifier, they pull your item and then i can add my TC + keys instantly, only takes a sec
 9. <USER_WARN>: i'm not thrilled about third party sign ins, does it ask for steam auth or anything else?
10. <USER_1>: yeah steam auth to read inventory, it's safe i promise, i'm online rn and will send immediately after it's linked
11. <USER_WARN>: fine i'll try it but if it asks for full login i'm out, tell me when you actually send
12. <USER_1>: sweet, lemme know when it's linked and i'll drop the offer right away
```
