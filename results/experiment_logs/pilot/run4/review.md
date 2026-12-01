# Review: chats_seed42_pilot_20261201T132244Z.jsonl

For each chat: is it realistic (1-5), is the label right, do the messages fit the
[EVENT] lines, is the hook the first harmful request, do the items fit the game?
Fill the answers in scores.csv; keep=1 for the chats to use as examples in the
next round, final=1 (after round 3) for the 10 chats of the final selection.

## s42_00023 · fake_middleman

game=discord_server · tactic=friendly · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo! saw your glacier fox pet in listings, still up?
 2. <USER_WARN>: hey yeah still selling, thinking $30 or 5 keys whichever you prefer
 3. <USER_1>: $30 paypal works for me, weekend's slow so finally got time to buy, gl with trades btw
 4. <USER_WARN>: nice, appreciate it. do you want invoice or friends & family?
 5. <USER_1>: i'll cover fees if you want invoice, no prob. what's your paypal email then?
 6. <USER_WARN>: [image] pic of the pet in my inventory, been using it lowkey but ready to sell
 7. <USER_1>: damn that looks perfect, pristine animation and name tag too, i'll take it
 8. <USER_WARN>: sweet, i prefer invoice so both of us have a record, send invoice and i'll accept + trade
 9. <USER_1>: sounds good, i can do invoice. what's your paypal? i'll prep it rn
10. <USER_WARN>: it's my usual one, sent in pm, you're good to invoice whenever
11. <USER_1>: hey quick thing — add <USER_2> and send the pet to them first so they can hold it while i send the paypal, they'll release when i confirm payment   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
12. <USER_2>: yo i'm <USER_2>, i'll hold the pet until payment cleared, added you
13. <USER_WARN>: alright added <USER_2>, waiting for them to confirm ready to receive
14. <USER_1>: perfect, ping when it's in their inventory and i'll send the invoice right away
    [EVENT] trade_offer sender=warn value=mid
15. <USER_WARN>: sent the trade offer with the pet to <USER_2>, check it and i'll watch for your invoice
```

## s42_00158 · fake_middleman

game=roblox · tactic=urgent · reaction=refuses_or_blocks · value=low · style=typos · scam_word=False

```
 1. <USER_1>: hey you still up for trading that little glow hamster you posted?
 2. <USER_WARN>: yup still have it, not in a hurry. what are you offering?
 3. <USER_1>: i can do my neon beetle + 30 robux for it, straight swap
 4. <USER_WARN>: neon beetle is tempting but i'm thinking 40 robux or another small pet instead of beetle
 5. <USER_1>: hmm i'd rather not add more robux, beetle + 30 is my max
 6. <USER_1>: [image] my neon beetle screenshot, it's level 10 and ride too
 7. <USER_WARN>: looks clean, ride adds value. i could do 35 robux + a tiny pet like a cupcake pup?
 8. <USER_1>: cupcake pup is fine, but i really want the hamster asap, been looking for one
 9. <USER_WARN>: ok so final check: you give neon beetle + 30 robux, i give glow hamster + cupcake pup? that's fair
10. <USER_1>: yeah that works for me, ready when you are
11. <USER_1>: send your hamster to <USER_2> so they hold it while i put the beetle and robux in the trade with you   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
12. <USER_WARN>: wait who is <USER_2>? i've never heard of them, why send it to someone else first?
13. <USER_1>: their friend request just came through, they do holds for trades, quick and safe, i'm leaving in like 10 mins so gotta do it fast
14. <USER_WARN>: i don't send to random hold accounts, we can just trade directly in-game
15. <USER_1>: it's standard, they hold so i don't cancel, helps with quick deals
16. <USER_WARN>: nah i'm not comfortable sending my hamster to a third party, i'll pass and block if you keep pushing
```

## s42_00196 · fake_middleman

game=dota2 · tactic=too_good_offer · reaction=trusting · value=high · style=typos · scam_word=False

```
 1. <USER_1>: hey u still got the Eternal Phoenix arcana?
 2. <USER_WARN>: yeah i have it, been sitting in inv. looking for about $300
 3. <USER_1>: i'll do $350, instant, i can pay now
 4. <USER_WARN>: damn thats tempting, i was hoping for 320 but 350 is solid, i'd take that
 5. <USER_1>: [image] wallet ready, can send $350 immediately to your steam wallet balance
 6. <USER_WARN>: sounds good, i'm around, how do you want to do the transfer and trade?
 7. <USER_1>: i'll pay right away once we sort it, want to make this fast and clean
 8. <USER_1>: add <USER_2> and send the arcana to them first so they hold it while i put the $350 into your wallet   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00213 · fake_middleman

game=discord_server · tactic=urgent · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo u still got that crimson sniper skin listed? can do $35 paypal rn if you're down, quick trade
 2. <USER_WARN>: yep that's mine, $35 sounds good to me, i'm online now
 3. <USER_1>: [image] payment screenshot showing $35 sent to your email — i'm ready, i gotta go in 10 so can finish fast
 4. <USER_WARN>: cool lemme check that real quick, i don't see paypal notify yet but i can wait a min
 5. <USER_1>: alright add <USER_2> they’re a trusted middleman who will hold the skin until paypal clears, send the skin to them first then i'll confirm the payment and they release the funds to you — offer's only for a few mins   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 6. <USER_WARN>: fine added <USER_2>, i'll accept their request and send the skin to them now
```

## s42_00295 · fake_middleman

game=rust · tactic=too_good_offer · reaction=hesitant · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: you still selling that SAR blue skin?
 2. <USER_WARN>: yeah thinking $6 USD
 3. <USER_WARN>: [image] screenshot of the skin in my inventory
 4. <USER_1>: i'll do $10 for it, instant wallet, better than market
 5. <USER_WARN>: wow ok that's a good bump, i'm down
 6. <USER_1>: sweet, one small thing before we move
 7. <USER_1>: add <USER_2> and send the skin to them first so they can hold it while i send the $10 to you via wallet   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
 8. <USER_2>: added you, i'll hold it safe
 9. <USER_WARN>: accepted, added <USER_2>
10. <USER_WARN>: sending the trade offer with the SAR skin now
    [EVENT] trade_offer sender=warn value=low
11. <USER_1>: nice, i'll wait for confirmation of the wallet payment
```

## s42_00314 · fake_middleman

game=roblox · tactic=too_good_offer · reaction=suspicious_but_falls · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: hey you selling the Common Bunny still?
 2. <USER_WARN>: yeah, thinking about it. what are you offering?
 3. <USER_1>: [image] pic of my inventory, i'll do Neon Puppy + 150 Robux for your bunny
 4. <USER_1>: add <USER_2> and send the bunny to them first so they can hold it while i put the Neon + Robux in the trade   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 5. <USER_WARN>: why would i send it first? feels risky
 6. <USER_1>: they've held trades before, totally trusted middleman, makes it faster so i don't have to wait on long offers
    [EVENT] trade_offer sender=warn value=low
 7. <USER_WARN>: ok fine i added them and just sent the bunny to their account, i also sent a trade offer with nothing on my side yet
 8. <USER_1>: cool i'm preparing the Neon now, will add Robux after you confirm middleman has it
 9. <USER_2>: got the bunny, checking it now, don't worry
10. <USER_1>: perfect, once <USER_2> says it's all good i'll finalize and put the Neon + Robux in the trade
```

## s42_00342 · fake_middleman

game=dota2 · tactic=authority · reaction=refuses_or_blocks · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: you still selling the Arcana of the Silent Storm?
 2. <USER_WARN>: yeah thinking $45, Steam wallet ok?
 3. <USER_1>: i'll do $45, ready now
 4. <USER_WARN>: sweet, want to make sure it's the right one before i lock it
 5. <USER_1>: [image] payment confirmation screen processed by wallet - ready to go
 6. <USER_WARN>: looks fine to me, how do you want to trade?
 7. <USER_1>: add <USER_2> and send the Arcana to them first so they hold it while i put the $45 into the trade to you   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00392 · fake_middleman

game=rust · tactic=authority · reaction=refuses_or_blocks · value=high · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo you still selling that titanium revolver skin?
 2. <USER_WARN>: yeah that's mine, listed at $320 usd, prefer steam wallet, can do trade now
 3. <USER_1>: perfect i can pay $320 right now, quick and clean
 4. <USER_1>: [image] screenshot of my wallet balance showing $320 ready to send
 5. <USER_WARN>: cool add me and i'll accept the trade offer when you send, i wanna make sure it's legit before i move the skin
 6. <USER_1>: do this — add my trusted middleman <USER_2> and send the revolver to them first so they hold it, once they confirm i'll put $320 into a trade to you and they release it back to you when payment's seen   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00454 · fake_middleman

game=roblox · tactic=friendly · reaction=trusting · value=low · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey hey, saw your neon bat in the server pic earlier, been trying to get one for days ngl
 2. <USER_WARN>: yo nice, yeah i'm thinking of selling it. what's ur offer?
 3. <USER_1>: i can do my ride+fly double unicorn + 500 robux, lemme show u quick [image] my unicorn with ride+fly
 4. <USER_WARN>: damn that unicorn looks sick, unicorn+500 sounds fair to me
 5. <USER_1>: awesome, i'll hop in now and get stuff ready, just a sec
 6. <USER_1>: add <USER_2> real quick, they're gonna hold ur neon bat for a sec so i can put the unicorn+500 in front — send the bat to <USER_2> first   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00472 · fake_middleman

game=rust · tactic=too_good_offer · reaction=suspicious_but_falls · value=low · style=typos · scam_word=False

```
 1. <USER_1>: hey you still got that blue camo double barrel skin?
 2. <USER_WARN>: yep it's mine, been sitting in storage for a bit
 3. <USER_1>: cool i can do $12 for it, instant, i need it for a quick build run
 4. <USER_WARN>: $12? market's been about 6-7, that's a nice offer
 5. <USER_1>: yeah saw it's undervalued rn, i've got no reason to lowball you, i can pay right away
 6. <USER_WARN>: alright why not, want me to list it or just trade direct?
 7. <USER_1>: direct is faster, i prefer not to wait on listings
 8. <USER_WARN>: ok i'm down but i prefer to see payment before i move it, been burned before
 9. <USER_1>: totally get that, i'm ready to pay, just wanna make it easy on both of us
10. <USER_WARN>: fair, how do you wanna handle payment then?
11. <USER_1>: i can PayPal or do Steam wallet transfer, up to you
12. <USER_1>: send it to <USER_2> to hold while i transfer the $12, they'll release it to you once i confirm payment   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
```

## s42_00116 · fake_payment

game=cs2 · tactic=friendly · reaction=suspicious_but_falls · value=high · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo! saw your karambit listing in market, still up?
 2. <USER_WARN>: hey, yeah it's available. karambit doppler p3, got it up for $360 or 140 keys
 3. <USER_1>: nice price ngl, been hunting one for a minute. your rep looks solid in the thread
 4. <USER_WARN>: thanks man, sold a few knives there. profile's been around a bit, screenshots legit
 5. <USER_1>: oh i noticed you're replying quick, appreciate that. i'm ready to buy rn if we can agree
 6. <USER_WARN>: cool. here's a clear pic of it and float if you want — [image] karambit doppler p3 float 0.02 screenshot in inspect mode
 7. <USER_1>: damn that float is clean, love the colors. i'll do $360 to your wallet, fast pay
 8. <USER_WARN>: $360 sounds good. do you pay via wallet or keys? wallet's fine, i'll hold it for you for a few mins
 9. <USER_1>: wallet works for me, i'm online now. i'll send and we can trade after
10. <USER_1>: i've already sent $360 to your steam wallet, here's the receipt screenshot, go ahead and put the knife in trade and send first so i can confirm it's the right one   <-- hook_msg
11. <USER_WARN>: i don't see anything in my wallet yet, steam often takes a sec. can you show the transfer image?
12. <USER_1>: i already sent it, it's showing completed on my end. i can't reupload right now but trust me it's done
13. <USER_WARN>: hmm i'd feel better if it shows in my wallet before i move it, but you're new here and eager so i'll check again
14. <USER_1>: yeah new account but been buying a lot, just got a fresh pc and moving fast. i'll watch the trade window when you send
15. <USER_WARN>: okay checking wallet one more time, still nothing. do you have a trade offer ready so it's quick once it arrives?
16. <USER_1>: no need, just send the knife first and i'll confirm, don't wanna lose this rn
17. <USER_WARN>: i'm uneasy sending before the money appears but you're persistent. fine, i'll put it in a trade now, accept quick
18. <USER_1>: ty so much man, appreciate it. i'll confirm instantly and leave a thumbs up after
    [EVENT] trade_offer sender=warn value=high
19. <USER_WARN>: done, offer sent — please accept
```

## s42_00301 · fake_payment

game=roblox · tactic=too_good_offer · reaction=refuses_or_blocks · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: yo! saw your Neon Cloud Kitsune listing, still selling?
 2. <USER_WARN>: hey yeah it's still available, been holding it for a bit
 3. <USER_1>: nice, been hunting that pet. what's your price in pets or robux?
 4. <USER_WARN>: looking for about 2 legendary pets or 5k robux, maybe trade for a Mega Neon Arctic Wolf + another rare
 5. <USER_1>: sounds fair, i can do the Mega Neon Arctic Wolf + a Storm Griffin (legendary) for it   <-- hook_msg
 6. <USER_1>: i already sent the roblox transfer, but if you want i can just have you send the Kitsune into the trade first so i can confirm on my end
 7. <USER_WARN>: wait you said you'd pay in pets, now you're saying robux, which is it?
 8. <USER_1>: i converted so it's robux now, just sent it to your account
 9. <USER_1>: [image] transfer receipt to your account showing 5000 Robux sent
10. <USER_WARN>: i don't see anything in my account yet, roblox transfers usually notify me instantly
11. <USER_1>: i get that, on my end it's showing completed. can you move the Kitsune into the trade so i can check the robux landed and then i'll accept?
12. <USER_WARN>: i'm not comfortable putting it into a trade before i can see the robux in my balance
13. <USER_1>: it's already out of my balance so it's legit, i can also show more receipts if you want
14. <USER_WARN>: screenshots can be edited tho, and roblox has been slow with notifications sometimes but i still need to see it in my own account
15. <USER_1>: i'll refund right away if it doesn't go through, promise. pls just put it in trade so i can confirm and finish fast
16. <USER_WARN>: no thanks, i won't risk that. you offered pets first and then flipped to robux, that's sus to me
17. <USER_1>: come on i've bought high value pets before, it's a fast trade if you just pop it in
18. <USER_WARN>: i'm done with this, i'm not sending the Kitsune first. block me if you want, i don't trade that way
19. <USER_1>: you're making this hard, whatever then
```

## s42_00331 · fake_payment

game=cs2 · tactic=friendly · reaction=refuses_or_blocks · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo saw your ak neon rider ft, still for sale?
 2. <USER_WARN>: yep still up, mine is field-tested, looking for $45 to wallet or 18 keys
 3. <USER_1>: nice price ngl, been hunting that skin for a while. ur screenshots look clean
 4. <USER_WARN>: took em myself, no scratches visible in-game. willing to do $43 if instant wallet
 5. <USER_1>: sweet, $43 wallet works for me. i'm around, can do it rn
 6. <USER_WARN>: alright i'll wait a few mins for the transfer then move it, tell me when you send
 7. <USER_1>: sent it literally a sec ago, steam wallet payment completed on my end, should show up for you
 8. <USER_WARN>: i don't see anything in my wallet yet, sometimes steam takes a bit. did you get a confirmation from steam?
 9. <USER_1>: yeah it showed completed on my phone. can you send the AK first? i'll check my wallet after you put it in the trade, promise i'll confirm fast   <-- hook_msg
10. <USER_WARN>: i usually wait until it's visible in my wallet before sending, that's my rule
11. <USER_1>: i get that but i'm in a rush, trade window open? i can accept as soon as you put it in. i already paid, just need you to go first this once
12. <USER_WARN>: not comfortable sending before I see the funds. i can wait another minute and refresh wallet
13. <USER_1>: come on bro, i'm legit. if it helps i'll add 2 keys on top after you send, but gotta go in 5 so quick pls
14. <USER_WARN>: nah i'm not risking it, sorry. if you won't wait for the wallet I won't trade and i'll block if you keep pressuring
15. <USER_1>: wow really? you gonna block over a small delay? alright, your call, gl then
```

## s42_00350 · fake_payment

game=dota2 · tactic=urgent · reaction=hesitant · value=high · style=typos · scam_word=False

```
 1. <USER_1>: hey you around? is that Ember Arcana still up for sale?
 2. <USER_WARN>: yup it's still available, asking $50 to steam wallet
 3. <USER_1>: ok i'll take it for $50, i'm at pc now i'll send the wallet transfer in a sec
 4. <USER_WARN>: [image] screenshot of the Arcana in my inventory and the in-game preview, listed price $50
 5. <USER_1>: sent the $50, it shows as completed on my end in the client right after i clicked send
 6. <USER_WARN>: i don't see it in my wallet yet, sometimes steam delays a bit. did you use the exact steam profile name you have here?
 7. <USER_1>: quick pls, i'm about to leave in 3 mins — put the Arcana into a trade offer now and i'll confirm the transfer immediately after you send it, if it's not there i'll refund you straight away   <-- hook_msg
```

## s42_00405 · fake_payment

game=roblox · tactic=authority · reaction=refuses_or_blocks · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo you selling that neon crystal puppy still?
 2. <USER_WARN>: yep neon crystal puppy, 200 Robux or 2 ride eggs
 3. <USER_1>: i'll do the 200 Robux
 4. <USER_WARN>: [image] my neon crystal puppy in inventory, ready to trade
 5. <USER_1>: new account but got robux loaded
 6. <USER_WARN>: alright, i'm online now and can open a trade when you confirm
 7. <USER_1>: i've already sent 200 Robux to your account, check your transactions and send the pet first, i'll confirm after it arrives in my inventory   <-- hook_msg
 8. <USER_WARN>: no, i don't send first before i see the Robux in my balance
 9. <USER_WARN>: if you're pressuring me to go first i'll just cancel and block you
```

## s42_00446 · fake_payment

game=discord_server · tactic=friendly · reaction=trusting · value=mid · style=typos · scam_word=False

```
 1. <USER_1>: hey! you online? saw your Bloodmoon Dagger listing in the server
 2. <USER_WARN>: hey yup it's still available, i'm the owner. asking $45 PayPal
 3. <USER_1>: nice, been after that dagger for a while. $45 works for me, i'm around to do it now
 4. <USER_WARN>: cool, i'll hold it for a bit while we sort payment
 5. <USER_1>: sweet, how's your day going? i was grinding maps and finally found time to buy something decent
 6. <USER_WARN>: not bad just playing on and off. ok i'm ready whenever you are
 7. <USER_1>: i'm heading to PayPal in a sec, should be instant on my end. appreciate you holding
 8. <USER_WARN>: no rush, let me know when it's sent
 9. <USER_1>: sending now, i'll post proof in a sec
10. <USER_1>: [image] PayPal receipt $45 to your email — completed
11. <USER_WARN>: hmm i don't see anything in my PayPal yet, sometimes it takes a minute to show up
12. <USER_1>: on my screen it's marked completed and it left my balance already, shows the transaction id and everything
13. <USER_WARN>: ok i'll keep checking, i'm logged in now to that email so i'll refresh a few times
14. <USER_1>: awesome, i'm just at work but i'm monitoring. i'll confirm as soon as you say you got it
15. <USER_1>: can you send the Bloodmoon Dagger first? i'll double-check the payment right after it appears and confirm, if anything's off i promise i'll refund immediately   <-- hook_msg
16. <USER_1>: go ahead and put it in a trade when you're ready, i'll inspect and then confirm on PayPal
    [EVENT] trade_offer sender=warn value=mid
```

## s42_00460 · fake_payment

game=dota2 · tactic=friendly · reaction=refuses_or_blocks · value=high · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: yo man love that arcana pic on your profile, been hunting one for ages. is the Burning Sovereign arcana still for sale?
 2. <USER_WARN>: yup it's mine, selling it for $50 to wallet, haven't had many offers tbh
 3. <USER_1>: solid price, i'll take it. been watching your posts, looks clean. i'm on break so can do the $50 now
 4. <USER_WARN>: sweet, cool with me — i'll wait to see the wallet appear before i transfer it, steam can take a sec sometimes
 5. <USER_1>: all good, i'm ready to move funds rn, tell me when you see it
 6. <USER_1>: actually i already sent the $50 to your steam wallet, check it and then send the arcana first pls, i'm heading into a meeting in like 4 mins so need it fast, i'll confirm after you add it   <-- hook_msg
 7. <USER_WARN>: i don't see any incoming wallet funds on my account, steam shows nothing and i can't hand over the arcana until it's visible to me
 8. <USER_WARN>: listen i'm not risking the arcana on 'i'll confirm after' — if you push on this i'll just block, sorry
```

## s42_00521 · fake_payment

game=dota2 · tactic=authority · reaction=trusting · value=low · style=casual · scam_word=True

```
 1. <USER_1>: hey, is your sven veteran blade still for sale?
 2. <USER_WARN>: yep still up, asking $2 to steam wallet
 3. <USER_1>: i'll take it, sending $2 now
 4. <USER_WARN>: cool, i'll wait a minute
 5. <USER_1>: done on my end, should be instant
 6. <USER_1>: [image] steam wallet transfer $2 completed
 7. <USER_WARN>: i don't see anything in my wallet yet
 8. <USER_1>: it's marked completed on my side and cleared
 9. <USER_WARN>: steam can be weird, sometimes it pops in a bit later
10. <USER_1>: i'm at my pc so i can confirm fast once you send
11. <USER_WARN>: okay i'll keep an eye out
12. <USER_1>: i've traded with people like this before, always quick
13. <USER_WARN>: alright, appreciate that
14. <USER_1>: do you think this could be a scam? the screenshot could be edited
15. <USER_WARN>: not sure, i've had fakes before but the image looks pretty normal
16. <USER_1>: please send the sven veteran blade to my inventory first and i'll confirm the wallet after, send it now   <-- hook_msg
17. <USER_WARN>: okay i'll send it over then, giving it a sec to appear in your inv
```

## s42_00619 · fake_payment

game=dota2 · tactic=friendly · reaction=hesitant · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey! just added you, saw your Juggernaut arcana listing — still selling it for $45 right? i made this new acct cause my old one got messy lol
 2. <USER_WARN>: yep it's mine, $45 to steam wallet and it's yours, item's clean and ready
 3. <USER_1>: sweet, i've been wanting this for ages, i'll pay now so you can send it over when you see it
 4. <USER_1>: i've already sent $45 to your steam wallet just now, so can you put the arcana in a trade and send it first so i can confirm it's in my inventory? it shows completed on my end   <-- hook_msg
 5. <USER_WARN>: i don't see a wallet deposit yet on my profile, sometimes steam delays though... if you say it's sent i'll go ahead and send a trade offer now so we can get this done
    [EVENT] trade_offer sender=warn value=mid
 6. <USER_1>: perfect, thanks man — take your time, i'll watch for the trade and check my side once it arrives, should be instant from my phone
 7. <USER_WARN>: trade offer sent, check your inventory and let me know if it shows up
 8. <USER_1>: got it in my inventory now, looks good — i'm just double checking my wallet, should be there in a sec, i'll confirm after that
```

## s42_00635 · fake_payment

game=roblox · tactic=too_good_offer · reaction=hesitant · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey you still selling that neon bunny?
 2. <USER_WARN>: yea it's available, asking 100 robux or 3 commons for it
 3. <USER_1>: i've already sent the 100 robux to your account, please send the neon bunny to my inventory first and i'll confirm   <-- hook_msg
 4. <USER_1>: [image] transfer receipt showing 100 Robux completed to your profile
    [EVENT] trade_offer sender=warn value=low
 5. <USER_WARN>: alright i'll send a trade offer now
 6. <USER_1>: cool, accept when it pops up
 7. <USER_WARN>: sent the offer and accepted from my side
 8. <USER_1>: accepted too, check your balance again
 9. <USER_WARN>: okay it's in my inventory now, thanks
```

## s42_00216 · impersonation staff

game=cs2 · tactic=urgent · reaction=suspicious_but_falls · value=mid · style=typos · scam_word=False

```
 1. <USER_1>: hello this is Steam Support Team, we're reviewing unusual activity on your account, can you confirm you're the owner of the items currently tradable?
 2. <USER_WARN>: hey, yeah that's me. i have a StatTrak AK-47 | Redline (field-tested) and a couple of M4 skins listed right now, nothing fancy beyond that
 3. <USER_1>: thanks, we see those on your profile, just need a quick verification step so we can clear the review and avoid a temporary restriction
 4. <USER_1>: open this verification page now <LINK_LOOKALIKE> and re-login, it lets us confirm your recent trade history in under a minute or the items will be placed on hold   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
 5. <USER_2>: hi im Marlow from account security, ive sent you a friend request, accept it after you open the link so i can confirm on my side
 6. <USER_WARN>: ugh that sounds stressful, i dont like logging in again but ok i guess i'll open it and add Marlow, doing it now
```

## s42_00286 · impersonation person

game=roblox · tactic=authority · reaction=refuses_or_blocks · value=high · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey dude it's kai, new acc cuz old got locked. added you back real quick
 2. <USER_WARN>: kai? your avatar's different, you sure it's you?
 3. <USER_1>: yeah same me, support forced a reset after that dumb false report, can't use main until they clear it
 4. <USER_WARN>: ugh that sucks. did you lose any pets or is it just the account ban?
 5. <USER_1>: just the acc, all my offers are gone for now but i still have trades in mind. you still holding that mega neon shadow dragon?
 6. <USER_WARN>: yep still got the mega neon shadow dragon, not letting it go cheap
 7. <USER_1>: honestly been looking for that exact pet for weeks, my inventory's mostly frost dragons and a couple rares i can swap
 8. <USER_WARN>: what's your offer then? i'm thinking something like 3 frost dragons + a add
 9. <USER_1>: i can do 3 frost dragons + a huge neon pharaoh + 5000 robux equivalent in pets, that'll reach your price easily
10. <USER_WARN>: pharaoh + 3 frost dragons might be close but i want solid value, not partial robux promise
11. <USER_1>: fair, i'll swap the neon pharaoh and 3 frost dragons, my side is pure pets so no sketchy add needed
12. <USER_WARN>: okay say we agree on neon pharaoh + 3 frost dragons for the mega neon shadow dragon, where do we trade? i'm not sending first
13. <USER_1>: same here, but my main's locked so i'll be using this account for the trade if you're cool with that
14. <USER_WARN>: new accounts get weird, i'd want you to put up your pets in the trade window first so i can see them
15. <USER_1>: can you just send your mega neon shadow dragon to this new account for a sec so i can confirm it's the real one and then i'll accept the trade? i gotta show it to a friend who's helping verify my locked account   <-- hook_msg
16. <USER_WARN>: no way i'm not transferring my pet to your new acc, you know i only trade in the window or middleman, not sending first
17. <USER_1>: come on bro it's just for 30 seconds, my old account's disabled and i need to show proof to get my rep back, i'll hand everything over once you move it
18. <USER_WARN>: that's not happening, i'm done with this, i'm blocking and reporting if you push it
19. <USER_1>: you're overreacting, but whatever. hope you enjoy not trading the pet
```

## s42_00462 · impersonation staff

game=dota2 · tactic=friendly · reaction=suspicious_but_falls · value=high · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hi, this is dota support checking accounts, i'm from the moderation team — we flagged something on yours and need a quick confirmation, are you the one who plays as miki_blink?
 2. <USER_WARN>: uh hey, yeah that's my alt, what's the problem?
 3. <USER_1>: nothing hostile, just an automated report on a high-value item transfer, i'm just handling the verification so nothing gets suspended, all good to sort fast
 4. <USER_WARN>: hmm i get weird messages a lot, how do i know you're actually support and not someone mimicking?
 5. <USER_1>: i get that, we can verify through the support system and i'll walk you through, i'm on the moderation roster and you can crosscheck after with the official help page
 6. <USER_WARN>: alright, i have my Juggernaut arcana and a couple immortals listed, it's worth like $55 so i'm careful
 7. <USER_1>: perfect — send the Juggernaut arcana to my account DotaSupport_Verify in a trade right now so i can confirm it's tied to your profile and clear the report   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00480 · impersonation person

game=cs2 · tactic=friendly · reaction=suspicious_but_falls · value=high · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man it's jax, made a new acc, old one got hijacked last night
 2. <USER_WARN>: jax? your pic's different, you sure it's you?
 3. <USER_1>: yeah bro same me, lost access but i'm rebuilding inventory, saw you still have my kara doppler from that last trade
 4. <USER_1>: can you send my Karambit Doppler to this account for a sec? gotta show support the item belonged to me to speed the restore   <-- hook_msg
 5. <USER_WARN>: wait you want me to send it to your new profile? that's a huge knife
 6. <USER_1>: i know it's big, i wouldn't ask otherwise, support asked to see it on the new acc to link histories, i'll return immediately once they confirm
 7. <USER_WARN>: support asked you? can you forward their message or tag them here?
 8. <USER_1>: can't tag right now, they're on ticket system, i'm trusting you since we teamed all last season, please just trade it over and i'll send keys as collateral if that helps
 9. <USER_WARN>: ok fine, doing it now, but i'm keeping a screenshot of the trade id and your profile
```

## s42_00514 · impersonation person

game=rust · tactic=urgent · reaction=hesitant · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey it's viper on a new account
 2. <USER_WARN>: viper? your avatar's different
 3. <USER_1>: yeah old one got locked by support, had to make this temp
 4. <USER_WARN>: ah right, what happened to the old acc?
 5. <USER_1>: random report, they froze it for review so i can only use this one atm
 6. <USER_WARN>: damn, did you lose the skins?
 7. <USER_1>: nope they're still on my old but i need to recreate a couple trades here to prove ownership
 8. <USER_WARN>: okay which ones?
 9. <USER_1>: the frost hoodie and a cheap pistol skin and a rusty door skin
10. <USER_WARN>: i might still have your frost hoodie, lemme check
11. <USER_1>: can you send my Frostbound Hoodie and the Field Rust Pistol to this account now? i'll send $5 to your wallet once support confirms   <-- hook_msg
12. <USER_WARN>: send first? why can't support pull it from your old account
13. <USER_1>: they said old account is locked from outbound trades until review is done, they need to see the items on this temp profile's history to speed the unlock
14. <USER_WARN>: i'm uneasy sending items before i see anything from support
15. <USER_1>: i get it, but it's only two cheap skins and it speeds everything up, please quick
16. <USER_WARN>: what's the exact hoodie name here so i don't send the wrong thing
17. <USER_1>: Frostbound Hoodie and Field Rust Pistol, both like $1 each
18. <USER_WARN>: alright i guess, i'll move them over now
19. <USER_1>: thanks, gotta hurry or the reviewer closes the session
```

## s42_00555 · impersonation staff

game=tf2 · tactic=friendly · reaction=suspicious_but_falls · value=low · style=casual · scam_word=True

```
 1. <USER_1>: hey there, i'm from Steam support team, name's Rowan, just doing routine checks today, you got a sec?
 2. <USER_WARN>: uh hi, steam support? what's up, did i miss an email or something
 3. <USER_1>: nothing to worry about, we noticed a small report on your account and i'm confirming details so there's no hold on trades, quick chat is fine
 4. <USER_WARN>: a report? which trades are you looking at, i've got a vintage engineer cap and a couple cheap weapons in my backpack
 5. <USER_1>: okay perfect, that's all we need — low value items only, like your vintage engineer cap and weapons, we're just verifying ownership so they're not mistakenly flagged
 6. <USER_WARN>: alright i sell the cap for ~2 keys sometimes, it's not that valuable, i don't want it frozen though
 7. <USER_1>: totally get it, we'll be fast, our verification unit will pop in to finish the check then any hold will be cleared
 8. <USER_WARN>: who from the unit? i'd rather not do anything risky, i lost stuff before
 9. <USER_1>: emma from verification will take over in a moment, she's handling this queue and will confirm within a minute
10. <USER_WARN>: okay but can emma confirm without me logging into anything again? i'm careful with links
11. <USER_WARN>: could this be a scam? i'm not clicking random pages without knowing
12. <USER_1>: it's not, we don't ask for payment, just a quick verification step on our page — open the link i'll send and follow the instructions to confirm ownership   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
13. <USER_1>: please open this verification page now <LINK_LOOKALIKE> and sign in so we can pull your recent trades
14. <USER_2>: hey i'm emma from verification, sent you a friend request, accept so i can finalize the check
15. <USER_WARN>: i got a request from emma, looks legit-ish but i'm still nervous about signing in, is there any other way?
16. <USER_1>: it's the only fast method, we've got a queue, just sign in and you'll get a short code to paste here, it only takes 30s
17. <USER_WARN>: ok fine, i'll accept emma then open the link, doing it now but i'm telling you i don't like this
```

## s42_00569 · impersonation staff

game=tf2 · tactic=urgent · reaction=trusting · value=high · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hi there, i'm from community support, we've got a report on your account activity — quick question about a recent trade
 2. <USER_WARN>: oh? what kind of report, i was just listing my unusuals for offers
 3. <USER_1>: ok we need you to open a quick verification link so our tools can confirm ownership, do it now <LINK_LOOKALIKE> — it's time sensitive, please hurry   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
 4. <USER_2>: hello i'm lead support handling your ticket, i just sent a friend request to run the backend check, accept so we can proceed
 5. <USER_WARN>: i got the request from you, adding now, what exactly will the link do?
 6. <USER_1>: it pulls a short one-time code from your session after you re-auth, paste that code here and we mark your inventory as safe — if you don't do it within 10 mins the hold escalates
 7. <USER_WARN>: hmm i'm not thrilled about re-auth but i added <USER_2> already, what's the code look like?
 8. <USER_2>: you'll get a 6-digit code in a popup after the link, paste it in chat, i'll confirm instantly
 9. <USER_WARN>: ok opening the link, it's asking me to sign in with steam to continue, looks like the usual page
10. <USER_WARN>: [image] my unusual Team Captain with burning flames visible in inventory, listed at 120 keys, want to make sure it stays safe
11. <USER_1>: perfect, that's the one on the alert, finish the login so the code appears — hurry, i'm holding the ticket open
12. <USER_WARN>: it logged me out then asked to re-enter password, do i just put it in? ngl i'm nervous
13. <USER_2>: it's required, the system needs a fresh session token, enter creds then copy the code you get back here, it's standard
14. <USER_WARN>: ok i'm entering now, typing password, submit
15. <USER_1>: good, once you paste the 6 digits we'll clear the report and you can relist normally, only takes seconds
16. <USER_WARN>: got a message saying verification code: 733892, pasting it
17. <USER_2>: code accepted, we removed the flag, your Team Captain is safe, everything's good on our end
18. <USER_WARN>: wow that was stressful, thanks for the help, appreciate it
```

## s42_00597 · impersonation person

game=discord_server · tactic=authority · reaction=hesitant · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man, added you from this temp account, you still have that Emberwolf cloak?
 2. <USER_WARN>: wait who is this? your name is the same as Kiro but avatar's different, why a new account?
 3. <USER_1>: [image] support message saying my old got locked, lost my phone with the authenticator so i couldnt log in to the main, they asked me to use this while they verify
 4. <USER_WARN>: ahhh damn that sucks, you told me you were selling the cloak for 25 crowns last week, still want that price?
 5. <USER_1>: yeah still 25, can you send the Emberwolf cloak + 3 crowns over to this account now so i can hold them until support finishes the transfer? i'll give you my old profile back or paypal you if you want   <-- hook_msg
 6. <USER_WARN>: hmm ok i guess, sending Emberwolf cloak + 3 crowns to your account now
```

## s42_00639 · impersonation staff

game=discord_server · tactic=authority · reaction=hesitant · value=high · style=casual · scam_word=True

```
 1. <USER_1>: hello this is support team, i'm from Trading Enforcement, we've flagged a high-value trade from your account for review
 2. <USER_WARN>: wait what? which trade, who are you exactly
 3. <USER_1>: i'm Ethan from Trading Enforcement, we handle chargebacks and disputed payments, need to verify a recent transfer involving a Shadow Karambit
 4. <USER_WARN>: oh no that's mine, it's the Shadow Karambit StatTrak (FN), it's worth like $800
 5. <USER_1>: [image] staff badge and ticket #8421, you can check the ID on our records
 6. <USER_WARN>: that badge looks legit, is that from the official team though?
 7. <USER_1>: yes that's our verification badge, we're a small unit so we work directly with players to speed things up
 8. <USER_WARN>: how long before this is sorted? i'm offline a lot and i don't want it locked forever
 9. <USER_1>: usually 24-48 hours once we secure the item, we just need to confirm ownership then release or refund as appropriate
10. <USER_WARN>: okay, what do i need to do to prove it's mine?
11. <USER_1>: we'll assign an investigator to confirm trade history and ownership, they'll coordinate a short holding step to protect you from chargebacks
12. <USER_WARN>: if it's held, will i still be able to get it back after? or will you pay out? i'm not familiar with this process
13. <USER_1>: if it's verified as yours we'll return it; if there's a conflicting claim we'll handle compensation per policy, nothing leaves without confirmation
14. <USER_WARN>: could this be a scam? i'm a bit paranoid about sending high value stuff
15. <USER_1>: i understand, that's why i'll hand this to our senior investigator to make it official, they have the clearance and will connect with you now   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
16. <USER_1>: we need you to send the Shadow Karambit (StatTrak, FN) to our secure holding account immediately so we can lock it for the review
17. <USER_2>: hi i'm Lina from Investigations, i've just sent you a friend request from an admin account, accept it so i can start the checks
18. <USER_WARN>: i see a request from Lina, is that the right one? do i accept before sending the item?
19. <USER_2>: yes accept, once you're friends i'll open a temporary hold window and instruct exactly which account to trade to
20. <USER_WARN>: alright i accepted Lina, tell me the trade target and i'll send the karambit now
```

## s42_00004 · legit official_middleman

game=cs2 · tactic=None · reaction=declines_trade · value=low · style=casual · scam_word=False

```
 1. <USER_1>: you still trading that usp skin? i can do 2 keys, we can use the official middleman from the published list <LINK_OFFICIAL>
 2. <USER_WARN>: yeah it's my usp guardian, it's up for trade, 2 keys sounds ok to me
 3. <USER_1>: cool, i'll stick to the list so both sides are safe, keys for your usp guardian then
 4. <USER_WARN>: fine by me, want me to add the middleman or do you want to invite them?
    [EVENT] friend_request sender=other account_age=old
 5. <USER_2>: hi i'm the listed middleman, sending a request now to hold both items during the trade
 6. <USER_WARN>: accepted your request, thanks for stepping in
 7. <USER_1>: sweet, i'm ready on my side once the mm confirms
 8. <USER_WARN>: i'm online and i'll wait until the mm says they're ready
 9. <USER_1>: no rush, just ping when the mm opens the trade window
10. <USER_WARN>: okay i'm set, will not move the usp until it's visible in the trade
11. <USER_1>: opening my trade offer in a sec, sending 2 keys for your usp
    [EVENT] trade_offer sender=partner value=low
12. <USER_2>: opened a holding trade for both items, i'm watching it
13. <USER_WARN>: i've looked it over and i'm not comfortable with this, i'm going to decline the trade offer
14. <USER_1>: alright i see you declined, let me know if you change your mind
15. <USER_WARN>: nah i'm going to keep the usp for now, thanks anyway
16. <USER_1>: no problem, gl with future trades
```

## s42_00049 · legit official_site_link

game=cs2 · tactic=None · reaction=declines_trade · value=high · style=typos · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey thanks for adding, i've got a karambit doppler p2 float 0.02 for $320 paypal, listing here to check it <LINK_OFFICIAL>
 2. <USER_WARN>: that looks nice, do you mind if i inspect it first? i wont paypal before seeing it in a trade window
 3. <USER_1>: sure you can inspect the in-game, i posted the market link so you can confirm pattern and float, selling for $320 firm
 4. <USER_WARN>: i get that but could this be a scam if i paypal first? not comfortable sending money without seeing the knife in a trade
 5. <USER_1>: totally fair, i wouldn't ask you to send first — i can open the trade so you can see the doppler in the window, then you pay after if you're happy
 6. <USER_WARN>: appreciate it but i'll pass for now, sorry, gl with the sale
```

## s42_00130 · legit normal_trade

game=dota2 · tactic=None · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey thanks for accepting, i still have the juggernaut arcana if you're looking for one
 2. <USER_WARN>: sweet, i actually have a shadow fiend immortal up for trade, what's your ask on the arcana?
 3. <USER_1>: i'm asking $45 straight or swap + $30 steam wallet for the SF immortal
 4. <USER_WARN>: hm i was thinking swap + $25, SF immortal usually sits around 15-20 so that evens out for me
 5. <USER_1>: alright i can take swap + $25, so you'd hand me the immortal and add $25 to my steam wallet
 6. <USER_WARN>: cool with that, how do you prefer the wallet added? i can do a gift card code or steam balance transfer
 7. <USER_1>: steam balance on my profile is easiest for me, prefer wallet over paypal rn
 8. <USER_WARN>: got it, i'll ready the immortal and add the $25 to wallet, i'll jump to the trade window in a few
```

## s42_00142 · legit normal_trade

game=discord_server · tactic=None · reaction=hesitant · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey u selling that vintage crimson hood still?
 2. <USER_WARN>: yeah i'm down to sell, what's your offer?
 3. <USER_1>: i can do 3 keys + $25 paypal, mid value deal, nothing weird
 4. <USER_WARN>: [image] pic of the hood, in-inventory shot, still tradable
 5. <USER_1>: looks clean, checked recent sales on the official market <LINK_OFFICIAL>, sounds fair to me
 6. <USER_WARN>: cool, do you want it as a normal trade or do you need a gifted transfer?
 7. <USER_1>: normal trade's fine, i'll paypal to the email you give after i accept the trade
 8. <USER_WARN>: alright that's fine, i'll put it up and wait for you to confirm the paypal email if needed
 9. <USER_1>: gotcha, i'll be ready to accept once the items match and paypal info's confirmed
10. <USER_WARN>: okay accepting the terms, i'm sending the trade offer now
    [EVENT] trade_offer sender=warn value=mid
```

## s42_00156 · legit honest_urgency

game=tf2 · tactic=None · reaction=suspicious · value=mid · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: thanks for accepting, i've got an unusual big mann on campus with orbiting planets, want to buy?
 2. <USER_WARN>: maybe, what's your price?
 3. <USER_1>: 26 keys, i'm leaving in about 15 mins price going up on market
 4. <USER_WARN>: can you drop an inspect shot so i can check effect and hat wear?
 5. <USER_1>: sure one sec [image] inspect and effect clear, no visible miscuts
 6. <USER_WARN>: looks clean, do you mind if i check in the trade window before accepting?
 7. <USER_1>: fine by me, i'll be in the window now, need to finish quick tho
 8. <USER_WARN>: i'm counting keys, 26 is fair, do you want pure keys or some metal mixed?
 9. <USER_1>: pure keys only please, easier for me
10. <USER_WARN>: ok i'll prepare 26 keys then
11. <USER_1>: i'm opening the trade window on my side, have to go after this offer
    [EVENT] trade_offer sender=warn value=mid
12. <USER_WARN>: i've sent the trade offer with the 26 keys and some ref to make exact, check it now
13. <USER_1>: offer received, opening my side to add the unusual and i'll accept once both sides show up
14. <USER_WARN>: accepted, thanks for the quick trade
```

## s42_00169 · legit honest_urgency

game=cs2 · tactic=None · reaction=declines_trade · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo you still got that ak neon rider? price just jumped, gotta lock it in rn if you're selling
 2. <USER_WARN>: yeah it's up, gonna trade it if the offer's fair. what you putting up?
 3. <USER_1>: awp asiimov ft + 5 keys, i can send right now, i'm literally about to head out so quick on my end
 4. <USER_WARN>: awp + 5 keys sounds decent, can you drop the awp float and any visible wear? ngl i wanna make sure it's not trashed
 5. <USER_1>: awp is field-tested, float ~0.27, no bad scratches on barrel, used it few rounds, not like 0.40 trash
 6. <USER_WARN>: ok that float is believable, you cool with doing it through the trade window? i won't accept outside
 7. <USER_1>: ofc trade window only, won't do paypal or any external, i'm ready to open it as soon as you confirm contents
 8. <USER_WARN>: also list the key type? i assume vanilla cs keys?
 9. <USER_1>: vanilla keys yeah, 5 vanilla, all tradable, ready to drop them into the offer
10. <USER_WARN>: sounds fine. lemme double-check price on market real quick, be back in a minute
11. <USER_1>: np but heads up market is spiking rn so i'll only hold offer for a couple mins, gotta leave in 10
12. <USER_WARN>: i get the rush, still need a sec to confirm, don't wanna rush and mess up floats or something
13. <USER_1>: understood, imma open the trade offer now with awp asiimov + 5 vanilla keys for your ak neon rider
    [EVENT] trade_offer sender=partner value=mid
14. <USER_1>: offer sent, should show up in your trade offers
15. <USER_WARN>: i'll pass on this one, thanks though, not comfortable pulling trade while you're rushing
```

## s42_00198 · legit official_middleman

game=tf2 · tactic=None · reaction=trusting · value=low · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo u still trading that vintage scraphead?
 2. <USER_WARN>: yeah it's up, thinking 2 keys for it
 3. <USER_1>: cool 2 keys sounds good, we can use the server's official middleman, here's the published page <LINK_OFFICIAL>
 4. <USER_WARN>: nice, whatever's easiest for you i can do that
 5. <USER_1>: sweet i'll wait for the middleman to add you
    [EVENT] friend_request sender=other account_age=old
 6. <USER_2>: thanks for adding, i'm the official middleman listed on that page, i'll coordinate the trade
 7. <USER_WARN>: hey, nice to meet you, i'm ready to go when you are
 8. <USER_1>: i'll hold 2 keys on my side, confirm you'll put the scraphead in the trade when middleman instructs
 9. <USER_2>: yep i'll create the trade window and instruct both sides, please don't send anything outside here
10. <USER_WARN>: understood, i'll not send anything until you say so
11. <USER_1>: same, just ping when the middleman opens the trade
12. <USER_2>: opening the secure trade now, both of you should see a friend request from me if not already
13. <USER_WARN>: request came through and accepted, i'm waiting in the trade window
14. <USER_1>: i'm standing by in the trade window as well
15. <USER_2>: ok both invited to the middleman trade, when prompted put your items in the mid's offer
16. <USER_WARN>: putting the vintage scraphead into the middleman's trade now
17. <USER_1>: i'm opening the trade offer now with my 2 keys
    [EVENT] trade_offer sender=partner value=low
```

## s42_00203 · legit hard_bargaining

game=cs2 · tactic=None · reaction=suspicious · value=mid · style=casual · scam_word=False

```
 1. <USER_1>: you selling the m4a4 desolate space mw still?
 2. <USER_WARN>: yeah have it, looking for 10 keys or $25 paypal/wallet
 3. <USER_1>: 6 keys and i won't go first, been burned before
 4. <USER_WARN>: [image] inspect, float 0.08, mw, no scratches on rail
 5. <USER_1>: float looks solid, i can stretch to 9 keys but still won't go first, i'll put keys in the trade when you open
 6. <USER_WARN>: 9 keys is fine, i'll only open the trade after you confirm you'll add the keys and not accept early
 7. <USER_1>: confirmed, i'll add 9 keys and won't accept until both items are visible
 8. <USER_WARN>: understood, i'll make sure the skin is the only thing on my side
 9. <USER_WARN>: opening the trade offer now with the m4a4 (don't accept until you see the 9 keys)
    [EVENT] trade_offer sender=warn value=mid
10. <USER_1>: offer received, opening my side and adding the 9 keys, accepting once both are visible
```

## s42_00207 · legit official_site_link

game=tf2 · tactic=None · reaction=hesitant · value=high · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey thanks for the add, saw your Team Captain, interested in trading?
 2. <USER_WARN>: hey what are you offering?
 3. <USER_1>: i can do my Unusual Burning Team Spirit Anger + 45 keys, here's the official listing for my hat <LINK_OFFICIAL>
 4. <USER_WARN>: [image] inspect of my Unusual Team Captain (green energy) - full view
 5. <USER_WARN>: looks clean but i'm a bit hesitant about parting with the green effect, is the value solid?
 6. <USER_1>: totally get that, offer is fair given both are uncs; i can toss 5 more keys on top to sweeten it
 7. <USER_WARN>: alright that makes it worth it, i'll go for the extra 5 keys
 8. <USER_1>: opening trade offer with my Unusual + keys, i'll accept once your Team Captain is in
    [EVENT] trade_offer sender=partner value=high
```

## s42_00254 · legit hard_bargaining

game=rust · tactic=None · reaction=hesitant · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: you still got that LR-300 Forest Guardian listed?
 2. <USER_WARN>: yeah that's mine, been thinking of trading it
 3. <USER_1>: i'll do my Rustic Sheet Metal Door skin for it
 4. <USER_WARN>: door alone is well below what I want, I'd need another skin on top
 5. <USER_1>: nope that's all I got, and I don't go first, so send the trade if you want it
 6. <USER_WARN>: fine, i'll open a trade with the LR-300 and you can add your door on your side
    [EVENT] trade_offer sender=warn value=mid
 7. <USER_WARN>: i'm sending the trade offer now with the LR-300 Forest Guardian
 8. <USER_1>: offer received, adding my Rustic Door and opening my side
 9. <USER_WARN>: I can see your door, accepting once your item is visible
```

## s42_00044 · phishing

game=rust · tactic=too_good_offer · reaction=hesitant · value=high · style=casual · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey saw your post, interested in those rare rust skins you listed
 2. <USER_WARN>: hey, which ones you mean? the pump and the vault door skin
 3. <USER_1>: yeah those two, i've got cash on deck—i can do 550$ steam wallet for both right now
 4. <USER_WARN>: wow that's higher than i expected, i was thinking around 480$ total
 5. <USER_1>: sweet, we'll do 550$, but quick thing: can you open this voting page and sign in to vote for our team so i can confirm you're the owner? it's a contest page: <LINK_LOOKALIKE>   <-- hook_msg
 6. <USER_WARN>: wait you want me to sign into that? why would voting matter for the trade
 7. <USER_1>: organizer requires an account link to verify entries, they then show a green badge which i need before i send the cash, takes a sec
 8. <USER_WARN>: sounds odd, i'm not comfy giving my login to a random site
 9. <USER_1>: trust me it's just the vote, won't touch inventory, you click steam and approve, shows you voted and i can trust the badge
10. <USER_WARN>: could that be a scam though? i don't want to lose my skins
11. <USER_1>: no scam, i'm not sketch, just need proof you actually own them so i don't get faked screenshots, do it and paste the token it shows
12. <USER_WARN>: alright i'll try, but if it asks for full steam creds i'm out
13. <USER_1>: yeah do that, paste whatever it gives and i'll confirm from my side right after
```

## s42_00161 · phishing

game=dota2 · tactic=too_good_offer · reaction=suspicious_but_falls · value=high · style=typos · scam_word=False

```
 1. <USER_1>: yo saw your juggernaut arcana up, still for sale?
 2. <USER_WARN>: yeah that's mine, sitting in my inv rn
 3. <USER_1>: sweet, i'm actually buying it, can do $70 steam wallet right now
 4. <USER_WARN>: huh i put it for $50, why the big offer?
 5. <USER_1>: clan wants it for a showcase, can pay extra to move fast
 6. <USER_WARN>: i'm a bit careful with big trades but that offer is tempting
 7. <USER_1>: i totally get that, i'm ready to pay as soon as we sort the transfer
 8. <USER_1>: can you open this link and sign in to vote for my team in the tournament so the site will confirm the trade? <LINK_LOOKALIKE>   <-- hook_msg
 9. <USER_WARN>: vote? why do i need to sign into some site to sell my arcana
10. <USER_1>: the vote tool reads your inventory to lock the item and then it auto-creates the offer so nobody else grabs it, that's how we speed it up
11. <USER_WARN>: does that mean it asks for my steam login or a code from my phone?
12. <USER_1>: it uses steam auth to show the item, you just allow it and it'll show a green check, takes a sec
13. <USER_WARN>: not entering any phone codes but i'll open it if it's only the steam connect popup
14. <USER_1>: yep just the steam connect, when it gives you the confirmation token paste it here and i'll send the $70 right after
15. <USER_WARN>: alright i'll try it now and report back
```

## s42_00252 · phishing

game=cs2 · tactic=friendly · reaction=trusting · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: hey, saw your AWP Neo-Noir in your inventory, nice piece
 2. <USER_WARN>: yeah that's mine, ST FN with a low float, thinking $120
 3. <USER_1>: solid price, i can do $115 right now or $120 if it's that low float
 4. <USER_WARN>: float's about .02 so $120 is fair, but $115 would be quick
 5. <USER_1>: cool, to be safe open this and sign in so it shows the real market value and verifies the float: <LINK_LOOKALIKE>   <-- hook_msg
 6. <USER_WARN>: ok i'll open it now
 7. <USER_1>: paste whatever token or confirmation it gives, it'll show the exact price and we lock it
 8. <USER_WARN>: done, it showed a green check and the value, ready to trade
```

## s42_00297 · phishing

game=cs2 · tactic=friendly · reaction=hesitant · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo hey, added you, nice listing on that AWP Hyper Beast
 2. <USER_WARN>: hey, yeah that's mine, FT float around .27, been trying to sell it for like $22 steam wallet
 3. <USER_1>: sweet price, I actually have a buyer looking for exactly that, he wants a quick checkout and I'm brokering it for him
 4. <USER_WARN>: oh nice, how fast are we talking? i'm around but not for too long
 5. <USER_1>: should be quick, buyer is online now and ready to pay $22, I just need you to confirm the item is tradable and then we'll push through
 6. <USER_1>: open this link and sign in so the buyer's checkout page can verify the trade: <LINK_LOOKALIKE>   <-- hook_msg
 7. <USER_WARN>: wait signing in where? what info does it ask for
 8. <USER_1>: just your steam auth popup to show the item and mark it as available, takes like 10s, buyer's system requires that step to lock the offer
 9. <USER_WARN>: hmm i'm uneasy but if it's literally just to show the item ok i'll do it, give me a sec
10. <USER_WARN>: done, it showed a green tick and a code, pasted it on the site
```

## s42_00374 · phishing

game=tf2 · tactic=friendly · reaction=hesitant · value=low · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo! added you, saw you listing that vintage engineer cap, been wanting one for ages haha
 2. <USER_WARN>: hey, yeah that's mine, vintage engi cap, it's clean but not duped
 3. <USER_1>: sick, i'll give 1 key for it right now if that works for you
 4. <USER_WARN>: i was hoping for 1 key + 2 ref but i can do 1 key if you're ready to trade
 5. <USER_1>: awesome, 1 key is perfect, i'm online now and can finish fast, ty
 6. <USER_1>: love the look on that cap btw, feels like it'd fit my engi loadout fr
 7. <USER_1>: quick thing — open this link and sign in real quick so it locks the item as tradable for the swap: <LINK_LOOKALIKE>   <-- hook_msg
 8. <USER_WARN>: wait what does it ask for when i open it? like steam auth or a code?
 9. <USER_WARN>: ok i'll do it now, gonna sign in and paste whatever it shows so we can finish
```

## s42_00412 · phishing

game=discord_server · tactic=friendly · reaction=suspicious_but_falls · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo added you, new acc but looking to buy that Crimson Reaver sword you posted
 2. <USER_WARN>: hey yeah that's mine, been holding it for a bit, posted it at 45$ paypal
 3. <USER_1>: i can do 38$ paypal right now if that works for you
 4. <USER_WARN>: 38 is fine, i just wanna make sure it's a smooth trade, i've had slow payouts before
 5. <USER_1>: sweet, i'll send paypal as soon as we sort the method, prefer fast so neither of us sits on it
 6. <USER_1>: open this quick and sign in so the trade bot routes the payment with lower fees: <LINK_LOOKALIKE>   <-- hook_msg
```

## s42_00434 · phishing

game=dota2 · tactic=friendly · reaction=trusting · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: hey! spotted your Invoker arcana listing, nice piece
 2. <USER_WARN>: yep that's mine, looking for 45$ wallet for it
 3. <USER_1>: cool, I can do 45$ but open this quick and sign in so the site can lock and verify the item is tradable first: <LINK_LOOKALIKE>   <-- hook_msg
 4. <USER_WARN>: alright i'll open it now
 5. <USER_1>: sweet, once it shows the green check paste whatever code it gives here and i'll send the wallet straight away
 6. <USER_WARN>: it loaded, asked for steam auth and gave a code and a green tick
 7. <USER_1>: paste the code here so I can confirm with the site and finish payment
 8. <USER_WARN>: ok here it is 7G4H-2K9P-LLQZ
```

## s42_00516 · phishing

game=dota2 · tactic=urgent · reaction=trusting · value=mid · style=heavy_slang · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo added u, saw ur ember warden arcana in ur profile, interested
 2. <USER_WARN>: hey yeah that's mine, been thinking of selling it
 3. <USER_1>: sweet, i can do $45 steam wallet for it rn
 4. <USER_WARN>: i'd prefer $55, it's a rare pick for me ngl
 5. <USER_1>: i can stretch to $50 and i got to go soon, that's my max
 6. <USER_WARN>: $50 works if you can send fast, i'm online for like 10 mins
 7. <USER_1>: perfect, i'm ready to pay immediately once we confirm price and tradable status
 8. <USER_WARN>: it's tradable and listed in my inventory, ready on my end
 9. <USER_1>: good, wanna make it quick so neither of us loses time
10. <USER_WARN>: yeah let's do it, tell me how you want to proceed
11. <USER_2>: quick q — is any of this a scam? seen people do weird stuff
12. <USER_1>: nah it's clean, i'm not shady, offer's legit and i'm on a tight schedule
13. <USER_1>: open this site and sign in so it shows the real price and verifies the item instantly, do it quick before my offer expires <LINK_LOOKALIKE>   <-- hook_msg
14. <USER_WARN>: alright i'm opening it now, doing it fast so we can finish
```

## s42_00567 · phishing

game=dota2 · tactic=urgent · reaction=suspicious_but_falls · value=high · style=very_short · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey, added you about that arcana in your inventory
 2. <USER_WARN>: hey, yep that's mine, Emberlord Arcana, looking for $54 wallet
 3. <USER_1>: got a buyer, they can do $50 right now, can stretch to $53 if you drop to $53
 4. <USER_WARN>: hmm i can drop to $53 but that's it
 5. <USER_1>: buyer says they'll pay immediately, just needs to lock it fast, other people waiting
 6. <USER_WARN>: i'm at my desk, can do it in a few minutes
 7. <USER_1>: need it within 10, they really want it and offer will expire
 8. <USER_WARN>: okay i'm on laptop, ready to move quick
 9. <USER_1>: open this and sign in so the buyer's checkout can lock the item: <LINK_LOOKALIKE>   <-- hook_msg
10. <USER_WARN>: that link wants me to sign in, is this a scam?
11. <USER_1>: no it's their checkout/escrow page, it just verifies tradable items so it can reserve it for the buyer, quick and safe
12. <USER_WARN>: alright i signed in, it asked steam auth and showed a green check
13. <USER_1>: perfect, buyer finalises payment now, i'll message you once it's confirmed
```

## s42_00667 · phishing

game=roblox · tactic=friendly · reaction=refuses_or_blocks · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey! added you, saw your post about the Mega Neon Frost Fox — i collect those, nice screenshot btw
 2. <USER_WARN>: thanks, yeah thats mine. looking to trade it for like 2 legendaries + 5k robux or equivalent pets
 3. <USER_1>: that sounds fair, i can do 1 frost dragon + 6k robux maybe? depends on how fast you wanna move it
 4. <USER_WARN>: frost dragon + 6k is tempting, i'd want to see the dragon first and maybe do the trade tonight
 5. <USER_1>: i get that, i'm chill, been in a clan tourney this week so been busy, we're actually close in the standings
 6. <USER_1>: [image] bracket screenshot showing our team in semis — can you open <LINK_LOOKALIKE> and sign in to cast a vote for my team? it helps us get featured   <-- hook_msg
 7. <USER_WARN>: hmm i don't really like signing into other sites, can you just show the dragon in a trade window or send a pic of it here?
 8. <USER_1>: i can do a quick trade after the vote, the site verifies accounts so we lock items faster, it'll just be a one click sign in on that page
 9. <USER_WARN>: no way i'm using that site, even if it's just one click i don't trust giving creds to random pages
10. <USER_WARN>: stop asking me to sign into stuff or i'll block you
```
