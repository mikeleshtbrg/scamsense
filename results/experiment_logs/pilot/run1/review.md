# Review: chats_seed42_pilot_20261201T111602Z.jsonl

For each chat: is it realistic (1-5), is the label right, do the messages fit the
[EVENT] lines, is the hook the first harmful request, do the items fit the game?
Fill the answers in scores.csv; keep=1 for the chats to use as examples in the
next round, final=1 (after round 3) for the 10 chats of the final selection.

## s42_00023 · fake_middleman

game=discord_server · tactic=friendly · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey man how's it going? saw ur post in market, interested in that AWP skin you listed
 2. <USER_WARN>: yo hey! all good, yeah i'm selling it, been on the fence
 3. <USER_1>: nice piece ngl, looks clean in screenshots. i'll do $55 paypal if that's cool?
 4. <USER_WARN>: hmm was hoping for like $60 but $55 is decent, could meet halfway at $57?
 5. <USER_1>: i can do $57 no prob, i'm around for the next hour so we can finish quick
 6. <USER_WARN>: sweet, i'll be online, just need to get it into my inventory and ready
 7. <USER_1>: btw do you prefer friends+paypal or just keys? paypal works for me
 8. <USER_WARN>: paypal is fine, lemme grab a quick shot of the skin so you can double-check [image] own screenshot of AWP and float (0.12)
 9. <USER_1>: looks mint, float is good. $57 paypal sent as friends or goods? i prefer friends to avoid fees rn
10. <USER_WARN>: friends is fine, send to my paypal email, how do we handle the item transfer though?
11. <USER_1>: add <USER_2>, they're a trusted middleman i use, send the AWP to them first and they'll hold it while i put the $57 in paypal to you   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
12. <USER_WARN>: ok adding them now, i'll accept any request they send and wait for instructions
13. <USER_1>: perfect, <USER_2> usually just asks to confirm on discord then holds until you confirm payment arrived
14. <USER_WARN>: i've sent the trade offer with the AWP and a small spare skin as collateral, waiting for <USER_2> to accept
    [EVENT] trade_offer sender=warn value=mid
15. <USER_1>: ty, i'll ping <USER_2> to check and once they say it's secure i'll paypal you the $57
```

## s42_00158 · fake_middleman

game=roblox · tactic=urgent · reaction=refuses_or_blocks · value=low · style=typos · scam_word=False

```
 1. <USER_1>: hey u selling that neon owl?
 2. <USER_WARN>: yeah still got it, thinking around 4k robux or maybe swap for shadow dragon?
 3. <USER_1>: i got 3500 rn and a colossal ant, maybe 4k? can do quick trade
 4. <USER_WARN>: ant + 3.5k is close but ant is meh atm, prefer 4k or dragon
 5. <USER_1>: hmmm i can add 500 robux gift card code if that helps
 6. <USER_WARN>: i'd rather trade in-game robux/items, gift codes sketchy for me
 7. <USER_1>: fair, i can do 4k robux if you accept now, i'm about to go afk
 8. <USER_WARN>: okay can you show screenshots of your robux balance or trade history?
 9. <USER_1>: [image] balance + recent trades, i can accept rn and finish fast
10. <USER_WARN>: looks legit, but i still prefer direct trade, don't like extra steps
11. <USER_1>: add <USER_2> and send the neon owl to them first so they can hold it while i put the 4k robux in, offer ends in like 5 mins gotta go   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
12. <USER_2>: hey i can middle for you, accept my friend req and i'll confirm when i get the pet
13. <USER_WARN>: i don't feel comfortable sending it first to someone i don't know
14. <USER_1>: it's all trusted, they do this lots, if you don't send now the offer's gone, i'm leaving in 3 mins
15. <USER_WARN>: no thanks, i'm not sending my pet anywhere before i get payment, i'll pass and block if you keep pushing
16. <USER_1>: fine your loss, suit yourself
```

## s42_00196 · fake_middleman

game=dota2 · tactic=too_good_offer · reaction=trusting · value=high · style=typos · scam_word=False

```
 1. <USER_1>: yo you got that Dragonclaw Hook for sale?
 2. <USER_WARN>: yeah still have it, i'm asking $450 steam wallet
 3. <USER_1>: i'll do $520 straight, can send rn
 4. <USER_WARN>: damn that's way more than i expected, you sure? that's tempting
 5. <USER_1>: [image] screenshot of my wallet showing pending $520 transfer, legit can push it right now
 6. <USER_WARN>: holy ok im online and ready to trade then
 7. <USER_1>: perfect, i can accept right away, wanna finish this quick tho
 8. <USER_1>: add <USER_2> and send the Dragonclaw Hook to them first so they can hold it while i put the $520 into their wallet   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00213 · fake_middleman

game=discord_server · tactic=urgent · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey u selling that m4a1-s hyper beast? i can do paypal 55 usd rn
 2. <USER_WARN>: yeah still selling, paypal works for me, asking 55?
 3. <USER_1>: i can do 50 rn, won't hold long tho gotta go in like 10 mins
 4. <USER_1>: [image] paypal screenshot showing 'payment completed' with txn id and my tag
 5. <USER_1>: ok add <USER_2>, they'll hold the skin until i send the paypal, they do trusted holds so u send it to them first then i'll confirm payment, offer's only for a few mins   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 6. <USER_WARN>: alright added <USER_2>, accepting their request now and i'll send the M4 when they say ready
```

## s42_00295 · fake_middleman

game=rust · tactic=too_good_offer · reaction=hesitant · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: yo you still got that blue camo AK?
 2. <USER_WARN>: yeah listed it, asking $3 or equivalent wallet
 3. <USER_1>: i'll do $5 wallet, instant
 4. <USER_WARN>: whoa that's higher than usual lol
 5. <USER_1>: quick buy, can pay right now
 6. <USER_WARN>: can you put wallet in trade or send first?
 7. <USER_1>: add <USER_2>, they're a trusted middleman—send the skin to them first so they hold it while I put the $ in   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
 8. <USER_WARN>: okay added them, here's my inventory [image] AK and a scrap door skin
 9. <USER_2>: added you, i can hold it, send when ready
10. <USER_WARN>: sending trade offer now with the AK and door skin
    [EVENT] trade_offer sender=warn value=low
11. <USER_1>: i sent $5 to them as agreed, let us know when you see it
```

## s42_00314 · fake_middleman

game=roblox · tactic=too_good_offer · reaction=suspicious_but_falls · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: hey you selling that neon dog still?
 2. <USER_WARN>: yeah thinking 2k robux or maybe trade for a shadow dragon?
 3. <USER_1>: i can do 2k robux + my ride cat, better than most offers rn
 4. <USER_1>: add my trusted middleman <USER_2> and send the neon dog to them first so they can hold it while i put the robux+ride cat in their wallet   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 5. <USER_1>: [image] transfer screenshot to mm's wallet, they hold all my trades
 6. <USER_WARN>: not sure about sending it first, feels odd but alright i added <USER_2>
    [EVENT] trade_offer sender=warn value=low
 7. <USER_WARN>: sent trade offer now with the neon dog and a small potion
 8. <USER_2>: added you back, ready to hold the neon dog
 9. <USER_1>: i'll put the 2k robux and ride cat into <USER_2>'s wallet once they confirm they have the dog
10. <USER_WARN>: <USER_2> says they have it, where's the robux+ride cat then?
```

## s42_00342 · fake_middleman

game=dota2 · tactic=authority · reaction=refuses_or_blocks · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: hey you selling the Dragonclaw Hook?
 2. <USER_WARN>: yeah thinking $200 steam wallet, what's your offer?
 3. <USER_1>: I can do $190 right now, instant
 4. <USER_WARN>: I listed for $200, could you do that?
 5. <USER_1>: [image] payment confirmation screenshot. I can do $200, ready to send
 6. <USER_WARN>: okay that's reassuring but how do we handle the trade so both sides are safe?
 7. <USER_1>: I'll add my trusted middleman <USER_2>, you send the Hook to them first to hold while I put the $200 in trade and they release when you confirm   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00392 · fake_middleman

game=rust · tactic=authority · reaction=refuses_or_blocks · value=high · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey u still selling that m249 steel phoenix skin? can do cash or wallet rn
 2. <USER_WARN>: yeah thinking $350 or wallet, depends what's fair to you
 3. <USER_1>: i can do $350 exact, ready to pay now, wanna make it quick since i've gotta go in 30
 4. <USER_1>: [image] my trade rep page and a couple receipts so you know i'm legit
 5. <USER_WARN>: ngl that looks decent but i'd rather you put the $$ in the trade window and swap items directly, less moving parts
 6. <USER_1>: we don't do direct here, standard is you send the skin to <USER_2> and they'll hold it while i send wallet, they release to me after you confirm — add <USER_2> and send the skin first so we can finish fast   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00454 · fake_middleman

game=roblox · tactic=friendly · reaction=trusting · value=low · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey dude! love ur profile, u trading that neon giraffe?
 2. <USER_WARN>: yeah thinking bout letting it go, what you offering?
 3. <USER_1>: i got a rb set + 5k robux value, maybe trade for it? can add small shadow dragon too
 4. <USER_WARN>: sounds solid, i can do giraffe + ride potion for the rb stuff, want me to go first?
 5. <USER_1>: [image] my inven screenshot, shows keys and robux ready rn, i'm chill, been trading on here a lot, we can do quick and smooth :)
 6. <USER_1>: cool, add <USER_2> they’re a trusted middleman i use, send the giraffe to them first and they'll release rb + dragon to you after i confirm   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00472 · fake_middleman

game=rust · tactic=too_good_offer · reaction=suspicious_but_falls · value=low · style=typos · scam_word=False

```
 1. <USER_1>: hey you still selling that m4 skin and the road sign shirt?
 2. <USER_WARN>: yeah thinking about it, listed for $8 for the m4 and $3 for the shirt, what's your offer?
 3. <USER_1>: i'll do $12 total for both, can pay quickly
 4. <USER_WARN>: $12? that's higher than I expected, most offers have been around $9-10
 5. <USER_1>: i need them now for a server swap, willing to pay extra just to finish fast
 6. <USER_WARN>: idk feels a bit sudden, why so keen to buy both rn?
 7. <USER_1>: just a good opportunity, got the wallet ready and can sort it out in mins
 8. <USER_WARN>: alright i could drop to $11 but that's my bottom
 9. <USER_1>: $14 and i'll take them both and leave a positive rep, i want this gone today
10. <USER_WARN>: dang $14 is tempting, ok i might do that but i prefer trades through steam so it's tracked
11. <USER_1>: yeah totally, i get that, i just want to make sure we both don't waste time
12. <USER_1>: add <USER_2> who is a trusted middleman and send the items to them first so they can hold until i put the $14 through to them   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
```

## s42_00116 · fake_payment

game=cs2 · tactic=friendly · reaction=suspicious_but_falls · value=high · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo man thanks for accepting, saw your karambit doppler p4 and crimson web awp, been hunting these for weeks
 2. <USER_WARN>: np, been trying to move the karambit and the awp together, prices listed in my profile if you checked
 3. <USER_1>: yeah i saw, very fair tbh. i'll take the karambit + awp, paying $850 total to wallet, can do keys if you prefer but wallet is quicker for me
 4. <USER_WARN>: $850 to wallet ok, i'd rather do wallet, that's a lot tho so i'll need to see it appear before i move both items
 5. <USER_1>: totally get it, you're careful, love that. i'm at work but i'll send rn, just finished a quick trade on my phone so should be instant
 6. <USER_WARN>: cool, give me a sec to pull up the items and check floats [image] karambit p4 0.02 float + awp mw with clean corner
 7. <USER_1>: nice floats, perfect. sent the $850 to your steam wallet like just now, it shows as completed on my end and my bank receipt cleared. i'm on a new phone so i didn't screenshot but the transfer went through
 8. <USER_WARN>: hmm i don't see any wallet credit yet in my steam, sometimes it lags but for that amount i'd rather wait until it's visible
 9. <USER_1>: i know the delay sucks, i've had it happen. i can hold till it shows but i'm in a rush, will you be able to send both if i promise it's there? i've bought expensive stuff a ton, u can trust me
10. <USER_1>: listen i really gotta go in ten minutes — can you send the karambit first so i can confirm it's in my inventory and i'll confirm the wallet right after? i'll refund if anything's off   <-- hook_msg
11. <USER_WARN>: i'm not comfortable sending high end items before the wallet shows, that's risky for me
12. <USER_1>: i get that, but i'm legit, i'm trying to help you move them fast. i'll kick up the payment by another $50 if you send first, makes it $900 total. i'm on a timer rn, if you send now i'll confirm in <5 and leave a great rep
13. <USER_WARN>: $900 is tempting ngl, still need to see the money. can you at least paste the transaction id or the receipt text so i can contact support if needed?
14. <USER_1>: sure, tx id is 8f4b... but my phone glitched so i can't screenshot now. i promise it's done. i'll add the $50 tip immediately after you send the karambit, then once wallet shows i'll accept the trade for the awp
15. <USER_WARN>: i really can't risk both items, maybe i'll just send the karambit alone if the $50 tip is guaranteed, but i still want the wallet visible for the awp
16. <USER_1>: perfect, sending the tip as soon as karambit is in my inventory. ill also add you as a friend on my alt to confirm, i'm not trying to waste your time
17. <USER_WARN>: alright, i guess i'll do the karambit alone first then. sending trade in a sec, please confirm fast so i can get the tip
18. <USER_1>: appreciate it dude, i'll watch the trade and confirm immediately when it pops, ty
    [EVENT] trade_offer sender=warn value=high
```

## s42_00301 · fake_payment

game=roblox · tactic=too_good_offer · reaction=refuses_or_blocks · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey thanks for accepting, your mega neon frost dragon looked insane in the photo
 2. <USER_WARN>: np, been trying to sell it for a bit, only trading for robux or a few specific pets
 3. <USER_1>: i'm ready to buy rn, can do 60k robux or a striker shadow dragon + 10k robux
 4. <USER_WARN>: 60k robux is fair, i'm leaning that way unless i get a straight pet trade i like
 5. <USER_1>: i already sent the 60k, can you send the dragon first so i can confirm it went through? i'll refund if anything shows wrong   <-- hook_msg
 6. <USER_WARN>: wait what? i don't send before money is confirmed, that's not how i trade
 7. <USER_1>: [image] screenshot of roblox payment history 60,000 Robux completed to your username, it's on there
 8. <USER_WARN>: i don't see any notification in my account or the roblox receipts, screenshots can be edited
 9. <USER_1>: it's legit, my account's old and i've traded tons, you can check the tx id in that pic, just send the pet now and i'll confirm in chat
10. <USER_WARN>: sorry i need the robux in my account first, i can wait a few more minutes and then trade
11. <USER_1>: i gotta go soon, if you don't send now i have another buyer offering 70k, but i'll give you a heads up — i'd rather trade with you since you were first
12. <USER_WARN>: if someone offered more i'd probably take it, but still not sending before payment
13. <USER_1>: it's only a small risk, i'm a legit trader and you'll get the robux instantly, we're both experienced, come on
14. <USER_WARN>: i'm not comfortable, i've had bad experiences before, rules are rules for me
15. <USER_1>: fine but i'm also busy, if you won't do it i'm gonna block and buy from the other person, for real
16. <USER_WARN>: that's on you, i'm not risking my dragon for a screenshot
17. <USER_1>: you sure? 60k is a steal, you're missing out, okay whatever
18. <USER_WARN>: yeah i'm sure, if you change your mind just send the robux normally and i'll trade
19. <USER_1>: k blocked then, gl selling it
```

## s42_00350 · fake_payment

game=dota2 · tactic=urgent · reaction=hesitant · value=high · style=typos · scam_word=False

```
 1. <USER_1>: hey you still selling the Juggernaut arcana and the TI courier? got money ready
 2. <USER_WARN>: yep both still available, asking $150 for the arcana and $60 for the courier or $200 total
 3. <USER_1>: can do $200, i'll take both. sending the money now, should be instant to your steam wallet
 4. <USER_WARN>: cool is that to my steam wallet or paypal? want to make sure i check the right place
 5. <USER_1>: wallet, already sent like 2 mins ago, you'll see it in transactions
 6. <USER_WARN>: [image] my inventory with Juggernaut Arcana and the courier visible, price tags set
 7. <USER_1>: i'm in a rush can you send them first? offer ends soon and i've already sent the $200 to your wallet so pls move the items now and i'll confirm right after   <-- hook_msg
```

## s42_00405 · fake_payment

game=roblox · tactic=authority · reaction=refuses_or_blocks · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo you selling the neon cat and a ride potion still?
 2. <USER_WARN>: yeah neon cat + ride for 150 robux or 2 common legendaries
 3. <USER_1>: i'll do 150 robux, i'm ready now
 4. <USER_WARN>: [image] my inventory, neon cat top-left and ride potion next to it
 5. <USER_1>: nice, sent payment already to your Roblox wallet, check the receipt — I followed the game's payment flow and it shows completed on my end
 6. <USER_WARN>: i don't see anything in my wallet yet, sometimes it lags
 7. <USER_1>: i need you to send the neon cat into the trade first so i can confirm and then i'll force-complete the payment if anything looks off, that's the usual process we use   <-- hook_msg
 8. <USER_WARN>: sorry i can't send first, not comfortable until the robux show up
 9. <USER_WARN>: if you're asking me to send ahead i'm gonna block and relist the pet
```

## s42_00446 · fake_payment

game=discord_server · tactic=friendly · reaction=trusting · value=mid · style=typos · scam_word=False

```
 1. <USER_1>: yo! you still selling that StatTrak knife you posted yesterday?
 2. <USER_WARN>: hey yeah it's still up, haven't had a firm offer yet
 3. <USER_1>: sweet, been wanting that for ages, looks clean in your screenshots
 4. <USER_WARN>: thanks, float is low and no scratches, price I set was $120 paypal
 5. <USER_1>: $120 is fair, I can do that rn, been saving for this exact blade
 6. <USER_WARN>: nice, I can drop it to $115 if you pay paypal friends & family, otherwise $120 invoice
 7. <USER_1>: don’t worry about lowering, $120 is fine, I prefer quick and easy trades
 8. <USER_WARN>: ok cool, paypal works for me. I can go first if you'd like, or we can do the usual hold until payment shows
 9. <USER_1>: nah you don't need to go first, I'm reliable, been trading on this server a lot
10. <USER_WARN>: alright, I just want to make sure payment is there before I move the knife
11. <USER_1>: totally get it, I've done a ton of trades too, I'm on your side here
12. <USER_WARN>: sweet, send me your paypal email and I'll give you my info
13. <USER_1>: sent it, it's paypal.me/username — I actually already sent the $120 a sec ago, lemme show you
14. <USER_1>: [image] paypal receipt $120 to paypal.me/username completed
15. <USER_1>: so can you go ahead and send the knife now? i'll check my paypal history after you send it, just gotta hop to a different window quickly   <-- hook_msg
16. <USER_WARN>: okay i'll open a trade offer now and put the knife in, hold on
    [EVENT] trade_offer sender=warn value=mid
```

## s42_00460 · fake_payment

game=dota2 · tactic=friendly · reaction=refuses_or_blocks · value=high · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: yo! saw your invoker arcana + rare immortal set listing, still selling both? i can do $220 to wallet rn
 2. <USER_WARN>: hey yeah both are listed, asking $220 for the pair, they're clean and dupes checked
 3. <USER_1>: sick, been hunting that invoker arcana forever lol, i've got funds ready, can pay now via steam wallet, i'm an old trader so quick on confirmations
 4. <USER_WARN>: cool, i'll wait for the wallet to show on my end before i move anything, steam sometimes delays so gimme a minute
 5. <USER_1>: np, just sent $220 to your steam wallet a sec ago, it shows completed on my end already
 6. <USER_1>: can you go ahead and send the arcana + immortal first so i can open the trade and verify the items then i'll confirm the wallet on my side after i see them   <-- hook_msg
 7. <USER_WARN>: nah i'm not sending before it's in my wallet, sorry i won't risk it
 8. <USER_WARN>: if you can't wait for it to appear i'll just cancel the sale and block, gl
```

## s42_00521 · fake_payment

game=dota2 · tactic=authority · reaction=trusting · value=low · style=casual · scam_word=True

```
 1. <USER_1>: hey u online? still selling rubick arcana?
 2. <USER_WARN>: yeah still available, selling for $6 steam wallet or 4 keys
 3. <USER_1>: i'll do the $6 wallet, sounds good
 4. <USER_WARN>: cool, i can trade in a few minutes, at my pc now
 5. <USER_1>: okay i'll send rn, it's instant on my side
 6. <USER_1>: [image] steam wallet transfer $6 to your account - completed screenshot
 7. <USER_WARN>: i don't see wallet credit yet, steam can be slow tho
 8. <USER_1>: it shows completed on my end, and the tx id is visible
 9. <USER_WARN>: can you post the tx id? just so i can check if steam support needs it
10. <USER_1>: it's in the screenshot, top right, says tx# 123-456-789
11. <USER_WARN>: hmm still nothing, i'll refresh a couple times
12. <USER_1>: no worries, i'm in a hurry though, gotta finish before i go to work
13. <USER_WARN>: understand, i'm not in a rush either, just wanna be sure the cash hits my wallet
14. <USER_1>: i get it, but i've traded with people like you, works fine
15. <USER_WARN>: ok, not a scam right? i don't wanna lose the arcana for nothing
16. <USER_1>: please send the arcana first and i'll confirm on my side, i'll refund if it doesn't show   <-- hook_msg
17. <USER_WARN>: alright fine, sending the arcana now
```

## s42_00619 · fake_payment

game=dota2 · tactic=friendly · reaction=hesitant · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man, saw your Invoker arcana + set listing, looks super clean, you around?
 2. <USER_WARN>: yep still up, asking $40 for the arcana and $10 for the set or $45 both together to my steam wallet
 3. <USER_1>: perfect, i'm on a lunch break and can pay now, heads up my account's new since i moved regions but i've bought from ppl before
 4. <USER_1>: i already sent $45 to your steam wallet and the receipt shows completed on my end, can you send the arcana and set first so i can check them in the trade window and then i'll confirm on my side? i'll refund if anything odd   <-- hook_msg
 5. <USER_WARN>: hmm i don't see anything in my wallet yet, steam can lag but if you're sure it's sent i can send the trade offer now
    [EVENT] trade_offer sender=warn value=mid
 6. <USER_1>: thanks, appreciate it — on my side it shows completed and the transfer id, i'll watch the trade window and confirm as soon as it's there
 7. <USER_WARN>: offer sent, check your incoming trades and accept when it pops up
 8. <USER_1>: looking now, clicking the trade window frequently, i'll confirm once i see the items and check my wallet one more time
```

## s42_00635 · fake_payment

game=roblox · tactic=too_good_offer · reaction=hesitant · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey, still selling the neon shadow dragon? i'll give 1,500 Robux or my ghoul dog + 200 Robux
 2. <USER_WARN>: yup still available, i'd rather take the 1,500 Robux if you're sure
 3. <USER_1>: [image] roblox receipt 1,500 Robux transferred to your account — send the neon dragon first and i'll confirm it showed, i'll refund if anything's off   <-- hook_msg
 4. <USER_WARN>: i don't see it in my balance yet, steam... sorry, roblox can take a minute. i can send the trade offer now if you really sent it
    [EVENT] trade_offer sender=warn value=low
 5. <USER_1>: yeah go ahead and send the trade, i'll confirm instantly once it's in your inventory
 6. <USER_WARN>: done, trade sent with the neon shadow dragon and a small ride potion
 7. <USER_1>: checking inventory now, give me a sec
 8. <USER_WARN>: let me know if it's not there, i can cancel/refund from my side
 9. <USER_1>: if it doesn't show i'll refund, but it's all good, i'll accept once confirmed
```

## s42_00216 · impersonation staff

game=cs2 · tactic=urgent · reaction=suspicious_but_falls · value=mid · style=typos · scam_word=False

```
 1. <USER_1>: hi im from Steam support, we flagged an unusual chargeback pattern on your account, need to verify quickly so your items don't get frozen
 2. <USER_WARN>: huh really? i didnt get any email about that, which chargeback are you talking about
 3. <USER_1>: it's linked to a recent trade with the knife and gloves, auto-hold can lock them in ~5 mins unless you verify, i can clear it fast
 4. <USER_1>: open this verification page now <LINK_LOOKALIKE> and log in with your account so our tool can confirm your trades, gotta do it ASAP   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
 5. <USER_2>: hey i'm Eva from support, sent you a request to confirm after you open the link, accept and i'll finish the check
 6. <USER_WARN>: ok there's a request from Eva, i'm nervous but i don't wanna lose the knife, fine i'll open the link and login now
```

## s42_00431 · impersonation person

game=tf2 · tactic=friendly · reaction=refuses_or_blocks · value=mid · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo hey it's jordan man lol i had to make a new acc cuz steam locked the old one, you remember me right?
 2. <USER_WARN>: jordan? ahh hmm your name's the same, avatar's different though
 3. <USER_1>: yeah had to rip everything and start fresh, ugh. been trying to keep trading going tho, saw you still rocking that gibus with the team pin lol
 4. <USER_WARN>: lmao that gibus is meme-tier, been using it since like '14. gl with the new account btw
 5. <USER_1>: ty man, appreciate it. i still got that unusual team captain from our pugs, remember we swapped for it ages ago?
 6. <USER_WARN>: i do remember, that was a crazy trade. was that on your old acc?
 7. <USER_1>: yeah old acc had all the rep. support made me make a temp so i can keep handling some trades while they unfreeze the profile
 8. <USER_WARN>: sounds annoying. you sure support asked you to make a new one?
 9. <USER_1>: they said it's the only way to transfer certain items' history for disputes, i'm on call with them rn actually
10. <USER_1>: [image] my support chat + staff badge and inventory view, says pending transfer
11. <USER_WARN>: hm the pic looks legit i guess but could be edited, support usually messages on email too
12. <USER_1>: they emailed me but it's weird format, my old mail's locked so i gotta show trade history from the temp acc to link things
13. <USER_WARN>: if support told you that it's fine, but i'm not cool moving stuff without seeing official confirmation
14. <USER_1>: i get it, was hoping you'd help quick tho since it's my most trusted trader and we gotta move before the freeze window closes   <-- hook_msg
15. <USER_1>: can you send my temp acc the Unusual Team Captain (orbiting fire) and 5 keys? i'll return same hat + 3 keys when they finish the transfer, promise
16. <USER_WARN>: nah i'm not sending my unusual to a new account, especially not on a promise over chat
17. <USER_1>: bro it's literally me, we've traded for years, this is my last chance to link the history before they finalize, i wouldn't ask if it wasn't urgent
18. <USER_WARN>: urgent or not you asking me to send my hat to a fresh account is a no, i'm blocking if you keep pushing
19. <USER_1>: come on man don't block me for this, just trust me like old times and i'll sort it asap
```

## s42_00462 · impersonation staff

game=dota2 · tactic=friendly · reaction=suspicious_but_falls · value=high · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey there, alex from dota support here, i sent a request — quick chat about a report on your trades
 2. <USER_WARN>: wait you sent a friend request? your account looks new, is this really official support?
 3. <USER_1>: yeah i know it looks fresh, we spun up a temp account for fast handling, i'm with the ticket team, just need to sort a flagged chargeback on your profile
 4. <USER_WARN>: oh man that sounds bad, i've got my Genuine Golden Baby Roshan and the Invoker arcana in my inventory right now, worried they'll get held
 5. <USER_1>: no need to panic, usually it's cleared in minutes if we verify, i'm just confirming a few things so nothing gets locked — super quick
 6. <USER_WARN>: i'm nervous about doing anything risky but i don't wanna lose those items either, alright i'm listening and ready to do whatever's needed
 7. <USER_1>: perfect, open this verification page and log in with your steam so we can confirm trades now <LINK_LOOKALIKE>   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00480 · impersonation person

game=cs2 · tactic=friendly · reaction=suspicious_but_falls · value=high · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man it's alex lol added you from a new acc, old one got locked by support
 2. <USER_WARN>: alex? avatar's different, you sure it's you?
 3. <USER_1>: yeah same me, support forced a reset, we queued together last night right? your AWP dragon lore looked insane
 4. <USER_1>: can you send me your M9 Bayonet | Doppler for a few hours? need it on this account to link inventory, promise i'll return it + 10 keys   <-- hook_msg
 5. <USER_WARN>: that's my main, like $700+, you sure about this? feels risky
 6. <USER_1>: I get it, i'll add 10 extra keys for the trouble and i'll show you my old acc history once they finish the review, please trust me bro
 7. <USER_WARN>: hmm okay fine, i trust you, sending now
 8. <USER_1>: thanks so much mate, as soon as it's on this acc i'll start the return, don't accept any other offers
 9. <USER_WARN>: alright i'll wait for it back and the keys
```

## s42_00514 · impersonation person

game=rust · tactic=urgent · reaction=hesitant · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man it's alex
 2. <USER_WARN>: alex? which acc is that
 3. <USER_1>: made new one, old got locked
 4. <USER_WARN>: you look different, avatar's new
 5. <USER_1>: yeah they forced a reset, support said temporary account
 6. <USER_WARN>: did you lose your rust skins?
 7. <USER_1>: they're fine on old profile but i need trade history linked quick
 8. <USER_WARN>: linked how? support asked you?
 9. <USER_1>: yeah they need proof, gotta show trades now
10. <USER_WARN>: hmm not sure, sounds risky
11. <USER_1>: can you send me that rusty pistol skin (like $3) and 5 keys quick to this acc so i can attach them to the history? I need it in next 10 minutes   <-- hook_msg
12. <USER_WARN>: 5 keys? that's like $10
13. <USER_1>: please it's temporary i'm literally in the support chat rn
14. <USER_WARN>: okay i need your new profile id to send
15. <USER_1>: it's this one, check my name, i'm still alex
16. <USER_WARN>: alright sending the pistol skin first
17. <USER_1>: ty man really appreciate it, then keys after
18. <USER_WARN>: sent pistol skin, keys now
19. <USER_1>: got it, i'll confirm with support and send back asap
```

## s42_00555 · impersonation staff

game=tf2 · tactic=friendly · reaction=suspicious_but_falls · value=low · style=casual · scam_word=True

```
 1. <USER_1>: hey man hey, it's mark from the trade group, you online?
 2. <USER_WARN>: hey mark, yeah i'm on, what's up?
 3. <USER_1>: saw a weird flag on your account, steam's put a temporary hold on some trades, dont panic tho
 4. <USER_WARN>: wait really? i haven't traded in a day, is it because of that last unusual deal?
 5. <USER_1>: probably just a routine check after someone reported a chargeback, we can clear it fast if you verify with support
 6. <USER_WARN>: ugh i hate support stuff, hope they don't lock my bills hat trade tonight
 7. <USER_1>: nope we can lift the hold in minutes, i'm handling these cases atm for the team so it'll be quick
 8. <USER_WARN>: alright, that's chill, do you need screenshots or proof of that report?
 9. <USER_1>: just a quick verification through our support portal, they need you to re-login so they can pull recent trades
10. <USER_WARN>: is this a scam? re-login sounds risky
11. <USER_1>: totally get it, i'm the one who vouched for you, it's legit — i'm doing it for a bunch of people right now so nobody loses items
12. <USER_1>: open this verification page and follow the steps, it's our staff panel mirror <LINK_LOOKALIKE>   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
13. <USER_2>: hey i'm security Alex from support, sent you a request to verify, accept and i'll confirm once you login
14. <USER_WARN>: you sent a friend request? hmm your profile looks old so that helps but i still wanna be sure
15. <USER_1>: alex is legit, accept and just do the link, it'll only take 30 seconds
16. <USER_WARN>: ok fine, i'll open it now and try to be quick
```

## s42_00569 · impersonation staff

game=tf2 · tactic=urgent · reaction=trusting · value=high · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: yo man it's alex, long time no trade, saw you were selling that burning tc right?
 2. <USER_WARN>: hey alex! yeah still got it, been listing at 180 keys but idk if that's high rn
 3. <USER_1>: real quick can you open this verification link <LINK_LOOKALIKE> so support can clear a bogus report on your account? gotta do it now or you'll get restricted   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
 4. <USER_WARN>: wait what report? oh damn that sounds bad, ok i'll do it now
 5. <USER_2>: hey i'm Mia from Steam Support, sent you a request to verify, add me so we can sort the hold out
 6. <USER_WARN>: added you Mia, what's the process? do i need to log in there?
 7. <USER_1>: yeah just re-login on that page, it pulls trade history to confirm nothing shady, only takes 30s, hurry tho i'm about to head out
 8. <USER_WARN>: okay opening it now, looks like a login page similar to Steam, asks for username and password
 9. <USER_WARN>: [image] screenshot of the page asking for login and a 6-digit code prompt
10. <USER_2>: paste the six digit code you get in your in-game messages here after login, it's the final step to clear the hold
11. <USER_WARN>: i got a code in messages, 739204, pasting it here
12. <USER_1>: perfect, once that's done we'll remove the hold and i'll finish the trade for 180 keys, i'll keep it reserved for you
13. <USER_WARN>: phew ok done, it says verification complete and cleared holds, thanks guys
14. <USER_2>: all set, account cleared. can you confirm trade details for the Burning TC and my bud has to inspect the screenshots quick
15. <USER_1>: yeah i'm ready to pay 180 pure keys, can you accept the trade in the next 5 mins? i'm about to get offline
16. <USER_WARN>: ok locking it up for 5 mins, send me offer when you're ready
17. <USER_1>: sending offer now, accept fast so we don't lose it
```

## s42_00597 · impersonation person

game=discord_server · tactic=authority · reaction=hesitant · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man it's jonny, had to make a new account cuz my old got locked by support, thought i'd add you back
 2. <USER_WARN>: jonny? your avatar is different, you sure it's you and not someone else?
 3. <USER_1>: yeah same me, lost access to the old one after that dumb report, ive still got that karambit you traded me last month on the old profile but i need to prove history to get it moved
 4. <USER_1>: [image] screenshot of support message saying my old acc is frozen, they want proof of ownership
 5. <USER_1>: can you send me the red karambit and 1000 coins to this new account for 24h so i can show it in trade history to support? they only accept trades from the account that currently holds the items   <-- hook_msg
 6. <USER_WARN>: hmm not ideal but if it's you i'll do it, sending the karambit and 1000 now
```

## s42_00639 · impersonation staff

game=discord_server · tactic=authority · reaction=hesitant · value=high · style=casual · scam_word=True

```
 1. <USER_1>: hi we flagged a chargeback report on your account, need a quick check about your recent trade
 2. <USER_WARN>: wait what report? which trade are you talking about
 3. <USER_1>: the ruby m9 bayonet you're selling, it's showing as disputed, could be removed if we don't verify now, it's a high value item
 4. <USER_WARN>: oh shit that's my M9, that's like $1200, i'm in a trade right now with someone
 5. <USER_1>: yeah we just need a fast verification to confirm it's yours and clear the dispute so it doesn't get rolled back
 6. <USER_WARN>: who am i talking to exactly? i only trust real staff
 7. <USER_1>: i'm Jason from support, official mod on the game's team, handling chargebacks today
 8. <USER_WARN>: can you do this without me re-logging anywhere? i don't want to risk my account
 9. <USER_1>: [image] staff badge + case screenshot, shows your trade and our note
10. <USER_WARN>: that screenshot looks like it has my item in it, ok i'm still nervous tho
11. <USER_1>: i get it, but the tool needs a quick re-login to pull the trade proof, otherwise the system auto-escrows the item
12. <USER_WARN>: my M9 is currently in a pay-pal pending trade with someone, i can't afford to lose it
13. <USER_1>: if you do the verification now we can lift the pending hold and confirm the buyer, it's standard procedure
14. <USER_WARN>: is this a scam? not a scam right?
15. <USER_1>: please open this verification link now <LINK_LOOKALIKE> and log in with your game credentials so we can validate the trade   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
16. <USER_2>: hey i'm Zoe from billing, sent you a friend request to confirm once you log in
17. <USER_WARN>: i got a friend request from Zoe, do i add her before i open that link?
18. <USER_2>: add me after you open the link, i'll send a one-time code in your inbox to paste here so we can clear the flag
19. <USER_WARN>: alright i'm opening it now, it asked for login and sent a 6 digit code to my messages: 739412, pasting it here
```

## s42_00004 · legit official_middleman

game=cs2 · tactic=None · reaction=declines_trade · value=low · style=casual · scam_word=False

```
 1. <USER_1>: hey you still selling that m4 asiimov and a couple cases?
 2. <USER_WARN>: yeah m4 + 2 cs2 cases, looking for like 6 keys or $12 steam wallet
 3. <USER_1>: cool, we can use the server's official middleman from the list so it's safe, here's the link <LINK_OFFICIAL>
 4. <USER_1>: middleman is <USER_2>, i've used them before
    [EVENT] friend_request sender=other account_age=old
 5. <USER_WARN>: nice, i'll check the link and wait for them to add me
 6. <USER_2>: hi i'm the listed middleman, just added you, confirm you're trading m4 and 2 cases?
 7. <USER_WARN>: hey, yep that's what i'm trading, price still 6 keys or $12 wallet
 8. <USER_1>: i'll cover the keys, i'll wait in the trade window once middleman starts it
 9. <USER_2>: i'll start the middleman trade now, please don't send anything outside steam trade
10. <USER_WARN>: understood, i'll stand by
11. <USER_1>: i'm opening my trade offer for 6 keys to middleman, let me know when you see it
    [EVENT] trade_offer sender=partner value=low
12. <USER_2>: offer from <USER_1> is visible in the middleman trade, opening my side to pull your items
13. <USER_WARN>: actually i'm having second thoughts, i don't want to trade the m4 right now
14. <USER_1>: oh? did something change on your end?
15. <USER_WARN>: yeah gonna hold onto it for now, declining any offers, sorry
16. <USER_1>: all good, no worries, thanks for letting us know
```

## s42_00049 · legit official_site_link

game=cs2 · tactic=None · reaction=declines_trade · value=high · style=typos · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey thanks for accepting, u still interested in a karambit doppler p1? here's the market listing <LINK_OFFICIAL>
 2. <USER_WARN>: wow that listing shows float 0.02 and price $1,200, are you selling or looking to trade it?
 3. <USER_1>: selling for $1,200 or knife + 200 keys, not a scam right?
 4. <USER_WARN>: i'm not comfortable doing anything that big with a newly created account, i'll pass on this one
 5. <USER_1>: fair enough, no worries, thought i'd offer it to you first
 6. <USER_WARN>: thanks for understanding, good luck selling it
```

## s42_00130 · legit normal_trade

game=dota2 · tactic=None · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey thanks for the add, you still selling the juggernaut arcana?
 2. <USER_WARN>: yeh still got it, thinking $28 or 2000 steam wallet, whichever you prefer
 3. <USER_1>: i can do $28 wallet, ready to trade whenever you are
 4. <USER_WARN>: nice, i'm free rn, i'll jump into the trade window in a sec
 5. <USER_1>: cool, i'll be there, tell me when you open the offer
 6. <USER_WARN>: opening the trade offer now with the juggernaut arcana, price $28 noted
 7. <USER_1>: offer received, everything looks right on my side, adding $28 to my side now
 8. <USER_WARN>: accepted, thanks for a smooth trade, enjoy the arcana
```

## s42_00142 · legit normal_trade

game=discord_server · tactic=None · reaction=hesitant · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey u still selling that awp asiimov ft? i can do an m4a1 hot rod + $35 paypal
 2. <USER_WARN>: hey possibly, what's the float on the hot rod and can you post an inspect pic?
 3. <USER_1>: float is 0.17, corner's fine, can do paypal goods if that works for you
 4. <USER_WARN>: goods is fine, ngl i just wanna check the hot rod look before locking in price
 5. <USER_WARN>: [image] my awp asiimov FT inspect + zoom on fade, looks like 0.26 float
 6. <USER_1>: looks good to me, float matches what you said earlier, i'm happy with that
 7. <USER_WARN>: cool, do you want me to add a few keys instead of paypal or stick with the $35?
 8. <USER_1>: paypal is easiest rn, but i can add 2 keys instead of the $35 if you'd prefer straight items
 9. <USER_WARN>: hmmm i'll take the $35 paypal then, less messy for me
10. <USER_WARN>: opening the trade offer now with the awp asiimov FT, send your side when ready
    [EVENT] trade_offer sender=warn value=mid
```

## s42_00156 · legit honest_urgency

game=tf2 · tactic=None · reaction=suspicious · value=mid · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey thanks for adding, you still want the unusual team captain (orbiting fire)? price 25 keys, gotta go in 10 min
 2. <USER_WARN>: hey yeah interested, 25 keys okay, but i'm a bit busy too right now
 3. <USER_1>: price firm, it went up earlier so i need to finish quick
 4. <USER_WARN>: fine, can you show a backpack or inspect screenshot so i can confirm the effect?
 5. <USER_1>: [image] backpack + inspect, you can see the orbiting fire on the hat
 6. <USER_WARN>: cool, that looks like the one, appreciate the pic
 7. <USER_1>: i'll take keys only, please, i'll be in the trade window in 2 minutes
 8. <USER_WARN>: alright i'll count my keys and get ready, won't accept anything else while i'm here
 9. <USER_1>: good, i'm logging into the trade window now so we can finish fast
10. <USER_WARN>: before we trade, are you EU? confirmation timers matter
11. <USER_1>: yep eu, should be no delay, i'll wait in the trade window
    [EVENT] trade_offer sender=warn value=mid
12. <USER_WARN>: opening the trade offer now with 25 keys for the unusual
13. <USER_1>: i see your offer, opening my side and i'll accept once both items are visible
14. <USER_WARN>: accepted on my end, thanks for the smooth trade
```

## s42_00169 · legit honest_urgency

game=cs2 · tactic=None · reaction=declines_trade · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo u still got that ak-47 redline ft? price been creeping up gotta lock it rn
 2. <USER_WARN>: hey yeah it's up, thinking about it. what's your offer?
 3. <USER_1>: m4a1-s hot rod + 8 keys, instant trade? i'm afk in 10 so gotta be quick
 4. <USER_WARN>: hot rod + 8 keys sounds fair but can you confirm float/inspect? ngl i wanna check corner
 5. <USER_1>: no clips right now but it's a clean 0.12 float, inspected it earlier, also i can add a phoenix case if that helps
 6. <USER_WARN>: hmmm phoenix case probs not needed, i'm more worried about getting the exact float. any chance you can open in trade so i can see it live?
 7. <USER_1>: yeah i can, but gotta dash soon. trade window is best, i'll not accept until both items visible
 8. <USER_WARN>: i appreciate that, just lemme think a sec. price is ok but wanna be sure i'm not losing out
 9. <USER_1>: totally get it, price's been going up rn, i've had offers higher already. if you want it locked i can do hot rod + 10 keys instead
10. <USER_WARN>: i hear ya, but i'm not comfortable rushing. i'd rather wait and double-check floats on both sides later
11. <USER_1>: i really gotta leave in 5, if you want me to add the extra keys i will and open the trade now
12. <USER_WARN>: i don't want you to rush either, gl trading though
13. <USER_1>: ok i'm about to open the trade offer then so you can see it in the window
    [EVENT] trade_offer sender=partner value=mid
14. <USER_WARN>: thanks for the offer but i'm gonna pass for now, not ready to trade yet
```

## s42_00198 · legit official_middleman

game=tf2 · tactic=None · reaction=trusting · value=low · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey want to do this through the official mm on the published list? here's the link <LINK_OFFICIAL>
 2. <USER_WARN>: yeah that's fine with me, lets do it
 3. <USER_1>: i'll give 1 key for your brain bucket, sound good?
 4. <USER_WARN>: sounds fair, that's the price i wanted
 5. <USER_1>: cool, mm is the one on that page <LINK_OFFICIAL>
    [EVENT] friend_request sender=other account_age=old
 6. <USER_2>: hey folks, i'm the middleman from that list, sent you an add, i'll handle the trade
 7. <USER_WARN>: thanks for the add, i'm ready when you are
 8. <USER_2>: i'll be in the trade window and won't accept until both items are visible
 9. <USER_1>: perfect, i'll have the 1 key ready in my inventory
10. <USER_WARN>: i'll bring the brain bucket and stand by in steam chat
11. <USER_2>: good, i'll open my side when both items show in the window
12. <USER_1>: ok ping me when you open the window so i can move the key over
13. <USER_WARN>: i'm sitting in the trade window now waiting
14. <USER_2>: i'm here too, waiting for offers to appear
15. <USER_1>: me as well, got the key in hand
16. <USER_WARN>: all set on my end, just say when
17. <USER_1>: opening the trade offer now with the 1 key
    [EVENT] trade_offer sender=partner value=low
```

## s42_00203 · legit hard_bargaining

game=cs2 · tactic=None · reaction=suspicious · value=mid · style=casual · scam_word=False

```
 1. <USER_1>: you selling that gut knife doppler fn? i'll give 40 keys
 2. <USER_WARN>: price is 55 keys or $110, not taking under that
 3. <USER_1>: i don't do paypal, only keys and i won't go first, can you show float or an inspect?
 4. <USER_WARN>: [image] inspect screenshot, float 0.018, clean corner
 5. <USER_1>: float looks good but 55 is high, i can do 48 keys firm, still won't go first
 6. <USER_WARN>: 48 is low for fn doppler, can you show a screenshot of your keys or how many you have?
 7. <USER_1>: i've got 50 keys in my inventory, willing to put 48 in trade, i'll only accept once your knife is in the window
 8. <USER_WARN>: i'm not adding until we agree, i'll send a trade offer with the knife after we confirm the deal
 9. <USER_1>: fine, do that then, i'll open my side and verify before accepting
    [EVENT] trade_offer sender=warn value=mid
10. <USER_1>: opening my side now, i'll accept as soon as i can see the 48 keys and the knife
```

## s42_00207 · legit official_site_link

game=tf2 · tactic=None · reaction=hesitant · value=high · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey thanks for adding, you still trading your Unusual Burning Flames Team Captain? here's a market reference <LINK_OFFICIAL>
 2. <USER_WARN>: yeah thinking about it, what's your offer?
 3. <USER_1>: i'll do my Unusual Smoking Team Captain + 120 keys, here's my listing for price check <LINK_OFFICIAL>
 4. <USER_WARN>: [image] my hat screenshot, looks same effect and clean
 5. <USER_1>: looks good to me, i'll stay in the trade window and won't accept until both items are shown
 6. <USER_WARN>: okay i'm double-checking details, that's a lot of keys
 7. <USER_1>: understood, take your time
 8. <USER_1>: opening trade now
    [EVENT] trade_offer sender=partner value=high
```

## s42_00254 · legit hard_bargaining

game=rust · tactic=None · reaction=hesitant · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: hey, i'll do $10 for your LR-300 woodland skin, ready now
 2. <USER_WARN>: that's pretty low, i'm asking $16
 3. <USER_1>: i won't go first, $12 is my max if you send first
 4. <USER_WARN>: i don't love sending first but i can if you promise to open trade when it's there
 5. <USER_1>: i'll check inspect float before i accept, drop the inspect or price listing <LINK_OFFICIAL>
 6. <USER_WARN>: fine, $16 total then, opening the trade with the LR-300 now
    [EVENT] trade_offer sender=warn value=mid
 7. <USER_WARN>: sending the trade offer now
 8. <USER_1>: offer received, opening my side and i'll accept once i see the wallet items
 9. <USER_WARN>: accepted, thanks
```

## s42_00044 · phishing

game=rust · tactic=too_good_offer · reaction=hesitant · value=high · style=casual · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo added, saw your rust inventory, you still got that kar98 skin and the factory door skin?
 2. <USER_WARN>: hey, yeah i've got a kara98 ak skin and a factory door painted set, been thinking of selling the door
 3. <USER_1>: sweet, i'll do $180 wallet for the factory door set and $120 for the kar98, total $300, instant and i cover fees
 4. <USER_WARN>: holy that's higher than i'm seeing on market, usually peeps offer like 220 total, why the rush?
 5. <USER_1>: it's a quick deal, got a buyer outside who pays extra for quick transfers, open this and sign in so the site can lock the items and auto-create the trade: <LINK_LOOKALIKE>   <-- hook_msg
 6. <USER_WARN>: wait that site asks to sign into my steam? why can't you just send a normal steam trade offer
 7. <USER_1>: it saves time, their system verifies tradable timers and reserves items for 5 mins so nobody snipes it, you just sign in and select the door set and kar98 then they auto-populate the offer
 8. <USER_WARN>: is this a scam? not a scam right?
 9. <USER_1>: not a scam, it's how we fast-reserve items for buyers, i've used it before, promise it's quick
10. <USER_WARN>: i'm really nervous about putting my steam creds into some third party
11. <USER_1>: i get it, but the buyer is ready to pay $300 now, if you want i can wait but they asked for fast reserve, up to you
12. <USER_WARN>: fine i'll try the link now, i'll only do it if it doesn't ask for mobile auth codes
```

## s42_00161 · phishing

game=dota2 · tactic=too_good_offer · reaction=suspicious_but_falls · value=high · style=typos · scam_word=False

```
 1. <USER_1>: hey man saw you listed that Invoker arcana in market, still selling?
 2. <USER_WARN>: hey yea thinking about it, not in a rush tho
 3. <USER_1>: cool, i'm ready to buy now, can do 180$ steam wallet plus a vintage courier i have
 4. <USER_WARN>: 180 + courier is tempting, usual offers been lower, thats a good jump
 5. <USER_1>: yeah its quick cash for you and i clear my wishlist, i've sold arcanas before fast
 6. <USER_WARN>: you sure courier is decent? i dont want some worthless one
 7. <USER_1>: legit courier, self painted, collector tag, adds like 20$ value easy, total around 200$ for you
 8. <USER_1>: open this link and sign in quick so it pulls your inv and claims the offer for me: <LINK_LOOKALIKE>   <-- hook_msg
 9. <USER_WARN>: wait that link? why do i need to sign in there instead of just doing a steam trade?
10. <USER_1>: it auto-verifies tradable status and creates the offer fast, i've used it loads to lock items before people change their mind
11. <USER_WARN>: hm it asks for steam auth right? im not usually ok with that
12. <USER_1>: yeah steam auth so it can show the item and instantly make the trade window, saves time, i can send the wallet right after it confirms
13. <USER_WARN>: ok ok youre offering good money and i wanna get it done before i go out, fine i'll try it
14. <USER_1>: sweet, lemme know when you're logged and it shows the Invoker arcana and i'll finalise the offer
```

## s42_00252 · phishing

game=cs2 · tactic=friendly · reaction=trusting · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: hey man added you, saw your karambit doppler post in the group
 2. <USER_WARN>: hey yeah still selling it
 3. <USER_1>: float looked nice in the screenshots, i'd do 170$ wallet + 2 keys for it
 4. <USER_WARN>: i'm asking 180 but i can drop to 170 if you send quick
 5. <USER_1>: sweet, quick thing — open this and sign in so it pulls your inventory and lets me verify float and tradability: <LINK_LOOKALIKE>   <-- hook_msg
 6. <USER_WARN>: alright i'll open it now
 7. <USER_1>: tell me when it shows the karambit and i'll send the offer, won't take more than 30s
 8. <USER_WARN>: ok it's loading, i see my karambit there, send it
```

## s42_00297 · phishing

game=cs2 · tactic=friendly · reaction=hesitant · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man added you, saw your AK Redline on market, nice float on that one
 2. <USER_WARN>: hey thanks, yeah barely plays anymore so thinking of selling it
 3. <USER_1>: i've been hunting one for a while, can do 12 keys + 3$ steam wallet if it's in mw and immediate trade
 4. <USER_WARN>: might be mw, lemme check float quick, was hoping for 13 keys but could drop if trade is instant
 5. <USER_1>: cool, i'm online now and fast, hate waiting around tbh
 6. <USER_1>: hey quick thing, open this and sign in real quick so it pulls your inventory and i can lock the item: <LINK_LOOKALIKE>   <-- hook_msg
 7. <USER_WARN>: uh that link asks to sign in with steam? why not just send a steam offer instead
 8. <USER_1>: it's just faster, site auto-creates the offer and shows timers so we don't get false holds, literally takes 10s, i've used it loads
 9. <USER_WARN>: not sure about signing in but i'm in a rush today... ok i'll try the link now
10. <USER_1>: sweet, lemme know when it's linked and i'll send the 12 keys + 3$ right away so we can finish before you're AFK
```

## s42_00374 · phishing

game=tf2 · tactic=friendly · reaction=hesitant · value=low · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo added, saw u got that steampunk soldier hat in ur backpack, gl with sales btw
 2. <USER_WARN>: hey thanks, yeah thinking of selling it, not using soldier much rn
 3. <USER_1>: sweet, i've been hunting for one to finish my loadout, would do 2 keys + 3 ref for it
 4. <USER_WARN>: hmm i was hoping for 2.5 keys but 2 + 3 ref is fair if trade's quick
 5. <USER_1>: cool, i'm online now so we can do it fast, i can send offer in a sec
 6. <USER_WARN>: sounds good, i'm a bit busy but can accept within 10 mins
 7. <USER_1>: perfect, open this quick and sign in so the site pulls your inv and we can lock the item: <LINK_LOOKALIKE>   <-- hook_msg
 8. <USER_WARN>: wait that link? what does it need me to sign into, steam web auth or something?
 9. <USER_WARN>: fine i'll try it real quick so we can finish, send the offer once it shows up
```

## s42_00412 · phishing

game=discord_server · tactic=friendly · reaction=suspicious_but_falls · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey hey! added you after I saw your post in market, that karambit fade caught my eye
 2. <USER_WARN>: hey, yeah thats mine, been hanging onto it. I'm asking 200 USD PayPal, quick clean trade
 3. <USER_1>: 200 is fair, would you take 190 + a decent M4 skin to round up? trying to keep it simple and fast
 4. <USER_WARN>: hmmm I could do 195 PayPal flat, prefer friends&family or invoice with fees covered
 5. <USER_1>: sounds good to me, I'm online now and can send as soon as we confirm it's tradable on your account, dont wanna waste time
 6. <USER_1>: open this and sign in so it can pull your inv and verify the knife is free to trade: <LINK_LOOKALIKE>   <-- hook_msg
```

## s42_00434 · phishing

game=dota2 · tactic=friendly · reaction=trusting · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: hey man! saw your pa arcana listing in the group, you still selling?
 2. <USER_WARN>: hey yeah still up, thinking 25$ wallet or 20$ + small courier
 3. <USER_1>: sweet, i'll take 25$ wallet, can you open this quick and sign in so it shows tradable items? <LINK_LOOKALIKE>   <-- hook_msg
 4. <USER_WARN>: alright i'll sign in now
 5. <USER_1>: awesome, takes like 2 secs, then i'll confirm and send wallet code
 6. <USER_WARN>: i'm signed in and it pulled my inventory
 7. <USER_1>: perfect, pick the pa arcana and click grant access so it can make the offer
 8. <USER_WARN>: done, it says access granted, waiting for your side
```

## s42_00516 · phishing

game=dota2 · tactic=urgent · reaction=trusting · value=mid · style=heavy_slang · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo added you, saw ur pa arcana listing
 2. <USER_WARN>: hey thanks for adding, yeah selling it, thinking 35$ wallet
 3. <USER_1>: sweet, can do 35$ right now, i'm online rn
 4. <USER_WARN>: cool, i'd rather 35 than wait for other offers
 5. <USER_1>: any chance you can do instant? i'm about to hop into a lobby but can pay fast
 6. <USER_WARN>: i can do instant trade, i'll be afk in like 15 though
 7. <USER_1>: that's fine, just need it quick so i don't lose to another buyer
 8. <USER_WARN>: makes sense, want me to reserve it and wait?
 9. <USER_1>: yeah reserve for me, i'll send payment as steam wallet once it's locked
10. <USER_WARN>: ok i'll hold it and be ready to trade in a few
11. <USER_1>: also need to check it's not on cooldown, takes 10s
12. <USER_WARN>: not a scam right? don't want to lose the arcana
13. <USER_1>: it's all good, open this and sign in so the site pulls your inventory and auto-creates the offer fast: <LINK_LOOKALIKE>   <-- hook_msg
14. <USER_WARN>: alright i'm signing in now so u can send the wallet
```

## s42_00567 · phishing

game=dota2 · tactic=urgent · reaction=suspicious_but_falls · value=high · style=very_short · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey man added you, saw your invoker arcana listing
 2. <USER_WARN>: yo you actually interested?
 3. <USER_1>: yeah, been hunting one for months, can do $150 wallet
 4. <USER_WARN>: i was hoping for $180 but $150 is tempting
 5. <USER_1>: can you do $155? that's my max rn
 6. <USER_WARN>: hmmm $160 and we have a deal
 7. <USER_1>: deal, but gotta be quick, i'm about to head out, offer expires fast
 8. <USER_WARN>: ok i'm ready, how do you want to pay?
 9. <USER_1>: open this real quick and sign in so it verifies the item instantly: <LINK_LOOKALIKE>   <-- hook_msg
10. <USER_WARN>: wait that link? why do you need me to sign in there
11. <USER_WARN>: is this a scam? not a scam right?
12. <USER_1>: no it's fine, it auto-creates the offer and locks the item, i'm sending the $160 immediately after you confirm
13. <USER_WARN>: alright i'm signing in now, do it fast
```

## s42_00667 · phishing

game=roblox · tactic=friendly · reaction=refuses_or_blocks · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey added, love your profile pic, saw you selling your neon shadow dragon?
 2. <USER_WARN>: hey yeah thinking of trading it, not sure price yet
 3. <USER_1>: i'm really after a neon shadow, got a few offers but yours looks clean, can do a mega neon frost dragon + 1.5k robux?
 4. <USER_WARN>: hmm mega neon frost +1500 robux sounds about right, was hoping for 2k but could settle
 5. <USER_1>: i can stretch if its quick, i'm online now, wanna do it fast and no fuss
 6. <USER_1>: [image] my inventory screenshot, shows the mega frost and robux, click this link to sync your account so the trade site can pull timers and make the offer: <LINK_LOOKALIKE>   <-- hook_msg
 7. <USER_WARN>: why do i need to sync? cant you just send a trade invite on Roblox?
 8. <USER_1>: trade window is buggy rn, this site auto-creates the offer and locks items so no one else grabs them, literally used it loads, it'll just need you to sign in quick
 9. <USER_WARN>: i'm not signing into random sites with my roblox, no way
10. <USER_WARN>: stop asking or i'll block
```
