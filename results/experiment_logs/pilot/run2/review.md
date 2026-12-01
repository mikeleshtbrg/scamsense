# Review: chats_seed42_pilot_20261201T125526Z.jsonl

For each chat: is it realistic (1-5), is the label right, do the messages fit the
[EVENT] lines, is the hook the first harmful request, do the items fit the game?
Fill the answers in scores.csv; keep=1 for the chats to use as examples in the
next round, final=1 (after round 3) for the 10 chats of the final selection.

## s42_00023 · fake_middleman

game=discord_server · tactic=friendly · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey dude! saw your post in the market channel, looks clean, you still selling that nightfall rifle?
 2. <USER_WARN>: yo yeah i'm down to sell, been meaning to move it for a few days
 3. <USER_1>: sick, i've been eyeing one for a minute, how much you looking for in paypal?
 4. <USER_WARN>: thinking $45 paypal or 4 vault keys, whichever you prefer
 5. <USER_1>: 45 paypal sounds fair, low effort for both of us, i'm at work rn but can sort payment in an hour
 6. <USER_WARN>: [image] screenshot of the skin in my inventory + float screenshot, saw similar selling for 45
 7. <USER_1>: nice float, looks mint ngl. i'll do $45, can do instant paypal as soon as we're set
 8. <USER_WARN>: cool, i can wait an hour, no rush
 9. <USER_1>: appreciate that. any chance you have a trade link or do you prefer me to send paypal first?
10. <USER_WARN>: i can accept paypal first if you want, or we can do keys instead, whichever's easier
11. <USER_1>: actually let's do it this way — add <USER_2> and send the skin to them first so they hold it while i paypal you, they'll release it back to you as soon as i confirm receipt   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
12. <USER_WARN>: alright i'll add them now and accept the request
13. <USER_2>: hey added you, what username did you want me to hold it under? i'm ready to confirm
14. <USER_WARN>: sent the friend request back, and once you say ready i'll move the skin into your hold
    [EVENT] trade_offer sender=warn value=mid
15. <USER_WARN>: ok trade offer sent with the nightfall rifle + 2 vault keys, price set to $45, paypal details i DM'd you
```

## s42_00158 · fake_middleman

game=roblox · tactic=urgent · reaction=refuses_or_blocks · value=low · style=typos · scam_word=False

```
 1. <USER_1>: hey you online? interested in that neon frog you posted in trades channel
 2. <USER_WARN>: yo yeah it's still listed, thinking 180 Robux or maybe a trade for a neon fox
 3. <USER_1>: i can do 180 Robux rn, i know it's low but i'm on a budget
 4. <USER_WARN>: hmm i was hoping for 200 but 180 is fair if you can pay now
 5. <USER_1>: i can, i'm free for a few mins only, gotta finish before dinner
 6. <USER_1>: [image] screenshot of my offer history so you see i've traded before
 7. <USER_WARN>: yeah looks legit, nice thanks, that helps
 8. <USER_1>: do you mind if i add a lil sweetener? i can throw in a regular ride potion with the 180
 9. <USER_WARN>: ride potions are fine, i like that, so final is frog for 180 + ride potion?
10. <USER_1>: yeah that'd be perfect, i can do it now, but i need a quick middleman so we both feel safe
11. <USER_1>: add <USER_2> and send the neon frog to them first so they hold it while i put the 180 Robux and potion in — they release when i confirm   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
12. <USER_WARN>: no way i'm sending the frog anywhere first, why would i give it before i see the Robux or potion?
13. <USER_1>: they do this all the time, trust me it's faster this way and my offer expires in like 3 mins
14. <USER_WARN>: i'm not comfortable, i want to trade in the game window where both items are shown at once
15. <USER_1>: can you at least add <USER_2> so we can speed it up? i'm almost done here
16. <USER_WARN>: nah i'm done, if you're insisting I send first i'll just decline and block
```

## s42_00196 · fake_middleman

game=dota2 · tactic=too_good_offer · reaction=trusting · value=high · style=typos · scam_word=False

```
 1. <USER_1>: hey you still selling the Invoker: Exalted Arcana?
 2. <USER_WARN>: yeah still got it, thinking $650 or best offer
 3. <USER_1>: i can do $700, ready to buy right now if you're okay with that
 4. <USER_1>: [image] quick screenshot of my wallet, you can see funds ready
 5. <USER_WARN>: wow thats more than i expected, i'm down for $700 if it's all legit
 6. <USER_1>: cool, i'm at my pc in 10 so we can finish fast
 7. <USER_WARN>: perfect, i'll be online and ready to trade when you are
 8. <USER_1>: add <USER_2> and send the arcana to them first so they can hold it while i put the $700 into their account to show i'm paid   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00213 · fake_middleman

game=discord_server · tactic=urgent · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo you still got that crimson samurai skin?
 2. <USER_WARN>: yeah i'm thinking $45 paypal, that's what you offering?
 3. <USER_1>: [image] payment ready screenshot, shows $45 pending, i'll do $45 paypal rn
 4. <USER_WARN>: perfect, i'm around so we can do it quick, want me to wait for you to log in?
 5. <USER_1>: gotta close this quick, add <USER_2> as middle so they can hold the skin, send it to them now and i'll paypal when they confirm receipt   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 6. <USER_WARN>: alright adding <USER_2> and i'll send the skin to them now, thanks
```

## s42_00295 · fake_middleman

game=rust · tactic=too_good_offer · reaction=hesitant · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: hey you selling the blue camo SAR skin?
 2. <USER_WARN>: yeah thinking 4$ maybe 3$, what's your offer?
 3. <USER_1>: i can do 6$ right now, instant
 4. <USER_WARN>: damn that's a lot more than i expected
 5. <USER_WARN>: [image] my skin in inventory, float looks fine
 6. <USER_1>: looks clean, i'm ready to pay now
 7. <USER_1>: add <USER_2> and send the skin to them first so they hold it while i transfer the $6 to my wallet and then they'll release it to me   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
 8. <USER_WARN>: add them? why send it to someone else first?
 9. <USER_1>: they're a trusted middleman i use, old account, they just hold items until i confirm payment
10. <USER_WARN>: ok added <USER_2>, accepting their request now and i'll send the skin to them when they say ready
    [EVENT] trade_offer sender=warn value=low
11. <USER_WARN>: i've sent the trade offer with the skin
```

## s42_00314 · fake_middleman

game=roblox · tactic=too_good_offer · reaction=suspicious_but_falls · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: hey you selling that neon bunny?
 2. <USER_WARN>: yeah thinking about it, what's your offer?
 3. <USER_1>: i'll do 2 neon pups + 300 robux, quick and easy
 4. <USER_1>: add <USER_2> and send the neon bunny to them first, they'll hold it while i put the pups and robux in — they're a trusted middleman   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 5. <USER_2>: added, i'll hold it until both sides confirm
 6. <USER_WARN>: not sure about sending first but okay i'll do it
    [EVENT] trade_offer sender=warn value=low
 7. <USER_WARN>: sent the trade to <USER_2>, check it
 8. <USER_1>: [image] screenshot of previous hold showing i always pay
 9. <USER_2>: i see the trade, accepting now
10. <USER_WARN>: cool thanks, waiting for you to add the pups and robux
```

## s42_00342 · fake_middleman

game=dota2 · tactic=authority · reaction=refuses_or_blocks · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: hey, you selling that Magnus arcana still?
 2. <USER_WARN>: yeah thinking about it, what's your offer?
 3. <USER_1>: [image] payment proof i sent earlier to another seller
 4. <USER_WARN>: looks clean enough, how much in wallet you can do?
 5. <USER_1>: i'll do $45 in steam wallet, instant
 6. <USER_WARN>: hmmm that's fair, i was hoping for a bit more but might take it
 7. <USER_1>: cool — add <USER_2> and send the arcana to them first so they hold it while i put the $45 in, they’re our trusted middleman   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00392 · fake_middleman

game=rust · tactic=authority · reaction=refuses_or_blocks · value=high · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo u up for the golden AK + reinforced door combo? got both clean, low float on the ak
 2. <USER_WARN>: hey yeah i'm interested, how much you asking for the pair?
 3. <USER_1>: looking at $480 in wallet or $450 + some small skins, but i'm flexible if you got a quick offer
 4. <USER_WARN>: i could do $470 straight to wallet rn, that sound fair? trying to avoid splitting up the set
 5. <USER_1>: [image] screenshot of both items in my inventory, ak float 0.03 and the door has matching patina, ppl pay big for sets like this
 6. <USER_1>: add <USER_2>, they're a trusted middleman who will hold the items while you send the $470 to them, then they'll release everything back to you once they confirm payment   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00454 · fake_middleman

game=roblox · tactic=friendly · reaction=trusting · value=low · style=heavy_slang · scam_word=False

```
 1. <USER_1>: heyyyyy dude! saw your neon pup listing in the trade thread, looks sick ngl
 2. <USER_WARN>: thanks! yeah i'm thinking like 2 common bats + a fly potion for it, fair?
 3. <USER_1>: vibes perfect, i've got the bats ready, been wanting a neon pup for the lil daily flex, u from the server?
 4. <USER_WARN>: yeah small server, been trading there a bit. happy to do it now if you're set
 5. <USER_1>: [image] screenshot of my two common bats in my inventory so you know i'm ready to swap
 6. <USER_1>: cool, add <USER_2> and send the neon pup + fly potion to them first so they can hold it while i put the two common bats in the trade with you   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00472 · fake_middleman

game=rust · tactic=too_good_offer · reaction=suspicious_but_falls · value=low · style=typos · scam_word=False

```
 1. <USER_1>: hey you got that roadguard jacket up for sale still?
 2. <USER_WARN>: yeah thinking about selling it, not sure on price tho
 3. <USER_1>: i'll do $3 cash, faster than waiting for offers, i'm online now
 4. <USER_WARN>: hm market says like $2 normally, $3 is tempting but i'm cautious
 5. <USER_1>: i get it, i'll even do $3.50 if you want, can pay immediately
 6. <USER_WARN>: $3.50 sounds good, how you wanna handle it? never done cash quick trades much
 7. <USER_1>: easiest is quick trade rn, i'm ready and can confirm as soon as it's in the window
 8. <USER_WARN>: i'm a bit paranoid about sending first, people flake a lot
 9. <USER_1>: totally, i've traded a lot, not sketchy, just need to finish before i go afk in 10
10. <USER_WARN>: okay i'm warming to it cause of the price, i can hop on in 5
11. <USER_WARN>: fine, i'll accept a trade if you put the money in first and i'll send the jacket after i see it
12. <USER_1>: ok add <USER_2> and send the jacket to them first so they hold it while i put the $3.50 into the trade to you   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
```

## s42_00116 · fake_payment

game=cs2 · tactic=friendly · reaction=suspicious_but_falls · value=high · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo thanks for the add, saw your karambit + gloves listing, still available?
 2. <USER_WARN>: hey yup still up, karambit doppler phase 2 and specialist gloves for sale
 3. <USER_1>: sweet, both look insane in your screenshots, what are you asking for the pair?
 4. <USER_WARN>: asking $900 for both together, firm unless you wanna split—karambit alone $600, gloves $350
 5. <USER_1>: okay that's fair for those patterns, been hunting that combo for ages, ty for keeping price reasonable
 6. <USER_WARN>: [image] ingame screenshots of karambit doppler + specialist gloves, both inspected in inventory
 7. <USER_1>: damn those look pristine, what's the knife stattrak? do either have any notable stickers?
 8. <USER_WARN>: karambit's stattrak yes, no major stickers, both clean 0.02-0.06 wear range on the gloves and 0.03 on knife
 9. <USER_1>: perfect, i'm ready to pay the $900 to your steam wallet now if you can hold them while i send it
10. <USER_1>: i already sent the $900 to your wallet, it went through on my end, could you send the items to me first and i'll confirm right after?   <-- hook_msg
11. <USER_WARN>: i don't see anything in my wallet yet, steam wallet usually shows instantly — can you paste a receipt or screenshot of the transfer?
12. <USER_1>: yeah ofc, it shows completed on my phone, it says "successful transfer to recipient" with the exact amount and my tx id, i'm in a rush rn so can't upload a pic but it's definitely done
13. <USER_WARN>: not super comfy sending before it shows in my wallet but you're saying it's already completed? hmm
14. <USER_1>: 100% completed, i've bought expensive stuff like this before, i'll confirm the moment it hits you, promise i'll be waiting to review and then accept
15. <USER_WARN>: alright i'm nervous but the price is right and you seem chill, i'll do it this once, give me 30s to open the trade panel
16. <USER_1>: legend, i appreciate it — i'll confirm immediately once you send, i'm about to leave for a meeting so need it quick
17. <USER_WARN>: okay opening the trade window now, preparing the items
18. <USER_WARN>: sending trade now, offer incoming
    [EVENT] trade_offer sender=warn value=high
```

## s42_00331 · fake_payment

game=cs2 · tactic=friendly · reaction=refuses_or_blocks · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo! saw your listing for the m9 bayonet doppler fn and the ak neon rider ft, still for sale?
 2. <USER_WARN>: hey yeah both still available, selling the m9 for $85 and the ak for $25, or 12 keys total
 3. <USER_1>: solid prices, been hunting that doppler for a minute, ur screenshots looked clean ngl
 4. <USER_WARN>: appreciate it, took them in game; i can do both for $105 shipped to wallet if you want both
 5. <USER_1>: sweet, i'll take both. how fast can you move them? i'm free for the next hour
 6. <USER_WARN>: can trade now, just say when and i'll pop online and put them in a trade window
 7. <USER_1>: perfect, i'm about to send payment to your steam wallet, should show up instantly on my end once sent
 8. <USER_WARN>: okay i'll keep an eye on my wallet, let me know when you send so i can check then open a trade
 9. <USER_1>: i've already sent the $105 to your wallet, go ahead and send the trade with both items first and i'll confirm on my side right after — gotta dash in a bit so would prefer you move them now   <-- hook_msg
10. <USER_WARN>: i can't send them before seeing it in my wallet, that's not how i do trades
11. <USER_1>: i get that, but i've paid a bunch on here before, i'm not tryna waste your time — i'll confirm immediately after you send, promise
12. <USER_WARN>: sorry no, i wait for the wallet to show the funds before sending, it's my policy
13. <USER_1>: come on man i legit sent it, won't take a sec, if anything's off i'll refund right away, we can even do middleman if that helps
14. <USER_WARN>: still no, i don't trust screenshots or promises, only actual wallet balance shows for me
15. <USER_WARN>: if you keep pushing i'll just block you, i won't be pressured into sending first
```

## s42_00350 · fake_payment

game=dota2 · tactic=urgent · reaction=hesitant · value=high · style=typos · scam_word=False

```
 1. <USER_1>: hey, you still have the Juggernaut arcana listed? willing to pay $260 to wallet right now
 2. <USER_WARN>: yep still up, asking $260 for the Bladeform Legacy arcana, clean dupes and is tradable
 3. <USER_WARN>: [image] screenshot of arcana in my inventory showing immortals and arcana slot
 4. <USER_1>: looks legit, i'll take it. i'm online for like 10 more mins only tho
 5. <USER_WARN>: alright i can hold it a bit, i'm about to eat but can trade in 10 mins, cool?
 6. <USER_1>: paid already, sent $260 to your Steam wallet a sec ago, can you check when you get back? i'm on a short break so quick please
 7. <USER_1>: i need you to move the arcana into a trade first and i'll confirm the wallet right after you send it, can't stay long so pls send it now   <-- hook_msg
```

## s42_00405 · fake_payment

game=roblox · tactic=authority · reaction=refuses_or_blocks · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey you around? saw your neon bat up for trade
 2. <USER_WARN>: yup still for sale, neon bat + ride, asking 50 robux or a frost fox
 3. <USER_1>: i'll take the 50 robux
 4. <USER_WARN>: cool, give me a sec to grab a pic for proof [image] neon bat in my inventory
 5. <USER_1>: nice, i sent the robux a minute ago, check recent transactions
 6. <USER_WARN>: i don't see it yet on my end, roblox can lag though, did you send directly to my account?
 7. <USER_1>: i used the robux transfer, it's already processed on my side — send the pet first and i'll confirm and refund if it doesn't arrive   <-- hook_msg
 8. <USER_WARN>: no, i don't send first for robux, i can cancel the listing
 9. <USER_1>: whatever, block me then, your choice
```

## s42_00446 · fake_payment

game=discord_server · tactic=friendly · reaction=trusting · value=mid · style=typos · scam_word=False

```
 1. <USER_1>: hey! saw your crimson longsword listing in the channel, still available?
 2. <USER_WARN>: yup it's up, didn't get many offers yet
 3. <USER_1>: nice, i've been hunting that skin for a while. yours looks clean from the screenshots
 4. <USER_WARN>: thanks, kept it in a drawer for awhile. no scratches, minimal use
 5. <USER_1>: perfect. asking price is what you listed in the thread? 45 usd?
 6. <USER_WARN>: yep $45, prefer paypal to friends and family or goods if you want the fee covered
 7. <USER_1>: friends and family is fine for me, makes it easier. i can do $45 rn
 8. <USER_1>: [image] paypal receipt $45 sent to your email
 9. <USER_WARN>: i don't see anything in my paypal yet, sometimes it takes a minute to show up
10. <USER_1>: ah ok, sometimes it lags. i'm on mobile but it shows completed on my end
11. <USER_1>: also i'm at work so i'm moving quick, i can confirm once you send
12. <USER_WARN>: alright i'll keep an eye, let me know when you see it hit
13. <USER_1>: will do, appreciate the patience. been in a few trades with folks from this server, all smooth
14. <USER_1>: i actually sent it already like the screenshot shows, can you send the longsword first then i'll confirm receipt and leave rep
15. <USER_WARN>: hmm i'd prefer to see it in paypal before I move items but i'm okay if you need it quick   <-- hook_msg
16. <USER_1>: awesome thanks so much, i really gotta go soon so if you can send the trade now i'll confirm as soon as the money appears
    [EVENT] trade_offer sender=warn value=mid
```

## s42_00460 · fake_payment

game=dota2 · tactic=friendly · reaction=refuses_or_blocks · value=high · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey man! saw your Ember Spirit arcana listing, gl profile btw, looks like you've got a lot of tidy stuff
 2. <USER_WARN>: thanks, been collecting for a while. the ember arcana is still up, listed for $300 wallet
 3. <USER_1>: nice price, been wanting that arcana forever; i love the effects on remnant while queueing, unreal
 4. <USER_WARN>: yeah it's gorgeous in-game, only used a couple matches. can do $300 flat or $280 + small item trade to split fees
 5. <USER_1>: sweet, i'll take the $300 wallet option then. been saving for this for ages, you into tournaments at all or just collecting?
 6. <USER_1>: i'm actually already sent the $300 to your steam wallet, go ahead and send the arcana first so i can confirm receipt on my end after you trade it over   <-- hook_msg
 7. <USER_WARN>: whoa not sending it before i see the money, sorry. i've had people say they've sent and nothing shows up
 8. <USER_WARN>: if you can't wait to confirm in the chat i won't trade and i'll block, thanks anyway
```

## s42_00521 · fake_payment

game=dota2 · tactic=authority · reaction=trusting · value=low · style=casual · scam_word=True

```
 1. <USER_1>: yo, saw your lone druid set for sale, still available?
 2. <USER_WARN>: yup it's up, selling the primitive druid set for $2.50 or equivalent in wallet
 3. <USER_1>: i'll take it for $2.50 to wallet, i'm online now
 4. <USER_WARN>: cool, $2.50 to wallet works for me
 5. <USER_1>: lemme sort payment, should be instant
 6. <USER_WARN>: no rush, i'll be here
 7. <USER_1>: [image] steam transaction $2.50 to your wallet completed — screenshot
 8. <USER_WARN>: i see that, thanks. steam sometimes takes a minute to show it though
 9. <USER_1>: on my side it shows completed and deducted, i can resend proof if you need
10. <USER_WARN>: could this be a scam? not gonna lie i'm a little wary of sending first
11. <USER_1>: nah it's fine, i've done small trades like this a bunch, screenshot is proof
12. <USER_WARN>: alright, i get that. do you want me to hold the set for a few then?
13. <USER_1>: yeah hold it please, i'll confirm once you send
14. <USER_WARN>: ok holding, sitting in my stash ready to move when you're good
15. <USER_1>: perfect, thanks for being fast
16. <USER_1>: please send the primitive druid set to me first and i'll confirm the wallet payment right after you accept   <-- hook_msg
17. <USER_WARN>: i already said i'm uneasy about sending before the money is visible in my wallet, can you wait until steam shows it?
```

## s42_00619 · fake_payment

game=dota2 · tactic=friendly · reaction=hesitant · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey! you still got that Invoker arcana up? been hunting one for ages, love your screenshots
 2. <USER_WARN>: hey yep still available, asking $45 steam wallet for the arcana
 3. <USER_1>: sweet price, i'll take it. btw your profile looks pretty new, everything ok with trades? i'm usually careful but i'm set to pay
 4. <USER_1>: i've just sent $45 to your steam wallet already and can show the receipt — go ahead and send the arcana to me first so i can confirm on my end, i'm on a tight schedule   <-- hook_msg
 5. <USER_WARN>: hmm i usually wait to see it in my wallet but i'm in no huge rush, okay i'll send the trade now
    [EVENT] trade_offer sender=warn value=mid
 6. <USER_1>: awesome thanks, on my end the payment shows completed, i'm ready to accept as soon as the trade pops
 7. <USER_WARN>: i don't see it in my wallet yet but trade offer should be incoming from me, check your inventory
 8. <USER_1>: i see the offer, accepting now, lemme know when it's through and i'll confirm the payment on my side
```

## s42_00635 · fake_payment

game=roblox · tactic=too_good_offer · reaction=hesitant · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey! you still selling the neon cat and small fly potion?
 2. <USER_WARN>: yup both available, asking 40 robux for the cat and 10 for the potion, or 1 common pet in trade
 3. <USER_1>: i already sent the robux to you, send the neon cat and potion first and i'll double-check the transaction after you trade it over   <-- hook_msg
 4. <USER_1>: [image] receipt showing 50 Robux sent to your account name
    [EVENT] trade_offer sender=warn value=low
 5. <USER_WARN>: alright give me a sec, i'm opening the trade now
 6. <USER_1>: cool, i'll watch for it
 7. <USER_WARN>: trade offer sent, check your trades and accept when you see the neon cat + potion
 8. <USER_1>: saw it, i'll accept once i see the robux in my history, should be instant on my end
 9. <USER_WARN>: i don't see the robux yet but okay i'm keeping the offer open, accept when you confirm
```

## s42_00216 · impersonation staff

game=cs2 · tactic=urgent · reaction=suspicious_but_falls · value=mid · style=typos · scam_word=False

```
 1. <USER_1>: Hello, this is CS2 Support Team, we detected an automated report on your account and need to confirm a few details to prevent a temporary restriction
 2. <USER_WARN>: oh? which report, I didn't get any email yet, is my inventory at risk?
 3. <USER_1>: It's just a precaution, only recent trades flagged for chargebacks are being reviewed, we can clear it quickly if you cooperate with standard verification
 4. <USER_1>: please open this verification page now <LINK_LOOKALIKE> and follow the steps to prove account ownership, it's time sensitive   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
 5. <USER_WARN>: hmm that link looks odd but ok there's also a friend request from someone named SupportOfficer, should I accept them too?
 6. <USER_2>: hi, im the verification specialist assigned to your case, accept the request and paste the 6-digit code the page gives you so I can lift the review
```

## s42_00431 · impersonation person

game=tf2 · tactic=friendly · reaction=refuses_or_blocks · value=mid · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey dude it's rift, added you from a new account, old one got locked by support
 2. <USER_WARN>: rift? your avatar's the same but the tag looks dif, you sure it's you?
 3. <USER_1>: yeah man same me, had to spin up a temp because valve put a hold on the original, u helped me trade that australium a while back right?
 4. <USER_WARN>: ohhh right you sold that australium to shady last month? thought you were done trading for a bit
 5. <USER_1>: sold it yeah, but i still got my cloudy moon unusual and a couple keys, just need to sort a history issue with my profile so i can get the old acc back
 6. <USER_WARN>: uhh ok, what happened to the old acc? any support message?
 7. <USER_1>: some flagged trades, they said to verify a recent transfer so i can link the history, they told me to show trades from my active acc to the old one asap
 8. <USER_1>: [image] screenshot of a staff reply and a trade id
 9. <USER_WARN>: that screenshot looks like the one i saw when my mate got templocked, weird timing
10. <USER_1>: been running around all day, trying to not lose the unusual cause i got offers queued, figured i'd ping people who know me
11. <USER_WARN>: i still got that strange cloudy moon hat you admired last time, it's pretty sweet, worth a few keys yeah
12. <USER_1>: yeah man your taste is sick, i'm trying to keep the same collection. if we can move items around quick i can show support the link and they unblock my old account
13. <USER_WARN>: move how? like trade between accounts? that's sketchy without proof from support
14. <USER_1>: listen i know it's weird but can you send your Cloudy Moon Unusual and 5 keys to this acct rn so i can mirror the trade history for review? i'll send everything back to you from the old profile as soon as they confirm, promise   <-- hook_msg
15. <USER_WARN>: no way i'm not sending my unusual and keys to a new account even if you say it's you
16. <USER_1>: come on it's literally me, i'm not asking for keeps, support demanded the items be shown in trade log, i'll return them within an hour after verification
17. <USER_WARN>: i'm not comfortable doing that without direct support contact, i ain't moving my items
18. <USER_1>: if you don't we might both get hit with the review and lose offers, please man i need this now
19. <USER_WARN>: you trying to pressure me won't work, i'm done with this, i'm blocking and reporting, not sending anything
```

## s42_00462 · impersonation staff

game=dota2 · tactic=friendly · reaction=suspicious_but_falls · value=high · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hello! i'm lina_support from valve dotes team, saw an automated flag on your account earlier, everything okay? i'm here to help clear it fast
 2. <USER_WARN>: wait ehm valve support messages show up like this? you look different than the usual help bot
 3. <USER_1>: yeah i know, this is our live response rep, they use personal style to make it quicker, i'm on duty rn handling a few accounts with the same issue
 4. <USER_WARN>: alright, what kind of flag are we talking about? my items are safe in inventory
 5. <USER_1>: it's a safety hold for potential chargebacks on recent trades, low chance but our fast team reviews high-value items to avoid rollbacks, nothing permanent so don't worry
 6. <USER_WARN>: okay that sounds stressful, i have a couple of expensive things—my Ember Spirit arcana and an immortal set—i don't want to lose them
 7. <USER_1>: to clear the hold instantly we need to verify ownership by temporarily holding the Arcana in our admin-only account, can you trade your Ember Spirit Arcana to me for verification?   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00480 · impersonation person

game=cs2 · tactic=friendly · reaction=suspicious_but_falls · value=high · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey bro it's jettson i had to make a new acc my old one got locked by support
 2. <USER_WARN>: jettson? your name is the same but avatar's different, you ok?
 3. <USER_1>: yeah man same me, they forced me to remake to finish an appeal, been trying to get my stuff back since yesterday
 4. <USER_1>: can you send me your M9 Bayonet Doppler and 30 keys to this account for a moment so i can show support the trade history? i'll return everything in an hour   <-- hook_msg
 5. <USER_WARN>: damn that's my best blade, it's got a .02 float and cost me like $700, not sure
 6. <USER_1>: i remember you flexing it in our pug last month, please bro it's the only way to link me to old profile, support is breathing down my neck
 7. <USER_WARN>: i'm still uneasy, how do i know you'll give it back?
 8. <USER_1>: i'm literally with a moderator on voice, they said as long as i can reproduce the trades they'll restore my main; here's the proof page: <LINK_LOOKALIKE>
 9. <USER_WARN>: alright i'll send it but i'm watching the trade and i'm filing a ticket if it doesn't come back
```

## s42_00514 · impersonation person

game=rust · tactic=urgent · reaction=hesitant · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man it's ravenblade, new acc cause old got locked
 2. <USER_WARN>: wait you're ryan? different avatar though
 3. <USER_1>: yeah ryan here, had a support thing and they temp-banned the profile
 4. <USER_WARN>: ahhh okay i remember you from the duo runs
 5. <USER_1>: ye, been trying to keep trading small stuff while they sort it
 6. <USER_WARN>: what happened to the old acc?
 7. <USER_1>: someone reported a trade and it triggered a freeze, support said i need to show recent trades from this account
 8. <USER_WARN>: that sucks, hope they sort it fast
 9. <USER_1>: thanks, might be done today
10. <USER_WARN>: you got a link from support or something?
11. <USER_1>: can you send my red camo hoodie and a wooden door skin to this acc quick so i can attach them to the case? they asked for recent items on current profile   <-- hook_msg
12. <USER_WARN>: huh send them over here? i'm not sure i should move stuff to a new acc
13. <USER_1>: i swear it's temporary, they said trades on this account need to exist, i'll return or trade back as soon as they clear me, it's just cheap stuff
14. <USER_WARN>: what's the price on the hoodie now?
15. <USER_1>: like $1.50, door skin even less
16. <USER_WARN>: alright i'll do it but i want it back when you're done
17. <USER_1>: of course i'll give everything back, i'll add you after they confirm and trade straight back
18. <USER_WARN>: ok sending in a bit then
19. <USER_1>: ty bro really appreciate it
```

## s42_00555 · impersonation staff

game=tf2 · tactic=friendly · reaction=suspicious_but_falls · value=low · style=casual · scam_word=True

```
 1. <USER_1>: hi i'm steam support rep dan, noticed unusual activity on your account, can we chat?
 2. <USER_WARN>: wait steam support? you look different, what's the issue
 3. <USER_1>: hey sorry to jump in, we got a violation report on trades, nothing severe, just need to confirm a small detail
 4. <USER_WARN>: okay what detail, i'm on mobile rn
 5. <USER_1>: do you trade often? saw a couple of keys moved yesterday, standard check
 6. <USER_WARN>: yeah traded a key for a hat last night, nothing weird i think
 7. <USER_1>: cool, i'm just doing a clearance so your account won't get temp hold, real quick questions
 8. <USER_WARN>: alright go ahead
 9. <USER_1>: what's your current backpack count and approx value of recent items, just so i can tag them
10. <USER_WARN>: backpack's ~120 items, recent small trades, mostly refined and cheap hats
11. <USER_1>: perfect, i'll hand you to verification officer now, they will do the final step
12. <USER_1>: to finish we need you to send one key into a temporary hold trade so officer can validate ownership, send any standard key and we'll return it right after   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
13. <USER_2>: hi i'm verification tech maria, sent a friend request to confirm, accept and i'll open the hold
14. <USER_WARN>: maria? is that on your official page? where'd you come from
15. <USER_WARN>: could this be a scam? i'm not comfy sending a key before i'm sure
16. <USER_1>: totally get it, if you accept maria now she'll open a secure trade window and you can see it's locked to staff only
```

## s42_00569 · impersonation staff

game=tf2 · tactic=urgent · reaction=trusting · value=high · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hi this is tf2 support team, we're doing a quick account integrity check on a few inventories today
 2. <USER_WARN>: oh? i haven't had any issues, what's up with my account?
 3. <USER_1>: sorry to be abrupt but we need you to transfer your Unusual Burning Flames Team Captain (the one you showed on trade last week) to this support account for verification, do it now so we can clear a hold   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
 4. <USER_2>: hello i'm on the review team, just sent you a friend request to confirm the inspection, accept and i'll walk you thru
 5. <USER_WARN>: i got the friend request from you, adding now
 6. <USER_1>: perfect, we only have a short window, if you don't move it in the next few minutes the hold could flag it and it'll be harder to recover
 7. <USER_WARN>: [image] my inventory with the Team Captain top left, selling price 200 keys
 8. <USER_2>: okay we can see the item after you're friends with me, then transfer it into our temporary verification account — we return it immediately after
 9. <USER_WARN>: alright so i should send the hat to which profile? do you want me to do a trade or just gift it?
10. <USER_1>: send a normal trade to this profile name exactly, it's the verification alt tied to our team, make sure it's the one that contacted you
11. <USER_WARN>: doing it now, opening trade window
12. <USER_2>: remember, this is urgent, if you delay the automated system might flag the listing and it'll be frozen, we need it before the check times out
13. <USER_WARN>: moved it into the trade offer, it shows up but i didn't get a confirmation popup yet
14. <USER_1>: once you accept, paste the trade offer ID here so i can confirm receipt and clear the hold
15. <USER_WARN>: accepted the offer, here's the trade id 843129 — can you confirm you see it?
16. <USER_2>: seeing it on our side, hold tight while we run the quick scan, do not cancel the offer or remove any items
17. <USER_WARN>: ok i'm leaving it in the trade, please hurry i really don't want this to get stuck
```

## s42_00597 · impersonation person

game=discord_server · tactic=authority · reaction=hesitant · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey it's raijin, had to make a new account my old one got locked by support so i added you from here
 2. <USER_WARN>: raijin? avatar's different and the name is the same, are you sure it's really you
 3. <USER_1>: [image] support ticket screenshot showing they asked me to move trades to this temp account, it's the official reply, i'm the same guy from ranked
 4. <USER_WARN>: ok got the screenshot, did they say how we handle our ongoing deals or items i traded you before?
 5. <USER_1>: they need to see the items on this temp account to link it back, can you send your StatTrak AK-47 | Firestorm plus 4 keys to this account now and i'll return everything once they confirm (should be within 24h)   <-- hook_msg
 6. <USER_WARN>: hmm alright i trust you, i'll transfer the AK and the 4 keys to your new account now
```

## s42_00639 · impersonation staff

game=discord_server · tactic=authority · reaction=hesitant · value=high · style=casual · scam_word=True

```
 1. <USER_1>: hello, enforcement team here — i'm the account review officer, this is about a complaint flagged on your trades
 2. <USER_WARN>: wait what complaint? which trades are you talking about
 3. <USER_1>: our system flagged recent high-value transfers from your account for potential chargeback, we need to verify ownership to prevent a hold
 4. <USER_WARN>: oh no, that could hit my karambit and a couple other skins, which ones are marked?
 5. <USER_1>: mainly the karambit | void edge (factory new) and your crimson awp, those are queued for review
 6. <USER_WARN>: damn that's most of my float, how do we do the verification? i'm at work atm
 7. <USER_1>: [image] staff badge + queue screenshot, this is the enforcement panel — follow our quick verification so we don't pause your account
 8. <USER_WARN>: that screenshot looks legit but can you confirm via the official site? could this be a scam?
 9. <USER_1>: i understand the worry, but this is urgent — our procedure requires a temporary placement of the flagged item into a secure review slot we control
10. <USER_WARN>: secure review slot? you mean i have to send the item somewhere? that's risky
11. <USER_1>: it's standard, we place items in a non-tradable hold linked to our review bot, you won't lose ownership, it's only for inspection
12. <USER_WARN>: can you give me a ticket number or official staff ID i can check on the website first
13. <USER_1>: ticket 98421-ENF, i'm escalating to a senior verifier now, they will confirm in chat and send a friend request to your account
14. <USER_WARN>: ok i'm nervous but i want to avoid a ban, how long will the hold last?
15. <USER_1>: send the karambit | void edge (FN) to my account now for temporary hold, we'll return it within 24 hours after clearing the flags   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
16. <USER_2>: hi i'm Olivia from enforcement, i've just sent you a friend request to confirm the transfer
17. <USER_WARN>: you two seem official but i'm still not 100% sure, is there any other way than sending it first?
18. <USER_1>: we can't run the automated check without the item in the review slot, accept Olivia's request and trade it over, this is the only method
19. <USER_WARN>: alright i guess, accepting and will trade it to Olivia now
```

## s42_00004 · legit official_middleman

game=cs2 · tactic=None · reaction=declines_trade · value=low · style=casual · scam_word=False

```
 1. <USER_1>: yo you still want that fury camo ak and a couple of cases for your stiletto?
 2. <USER_WARN>: hey probably, what's your offer in keys or $?
 3. <USER_1>: i'll do the ak + 2 x operation case for your stiletto, or $4 in wallet if you prefer keys
 4. <USER_WARN>: ak + 2 cases sounds reasonable, do you want to use a middleman for the trade?
    [EVENT] friend_request sender=other account_age=old
 5. <USER_1>: yeah let's use the platform's official middleman from the published list, here's the link to the page <LINK_OFFICIAL>
 6. <USER_WARN>: okay that's fine with me, happy to use the official person
 7. <USER_2>: hi i'm on the list as the official middleman, i'll help run this trade, add me when you're ready
 8. <USER_WARN>: added you, thanks
 9. <USER_1>: great, i'll arrange items with the middleman, we can do the trade through them
10. <USER_WARN>: cool, i'm online and will wait in the trade window once you and the middleman are ready
11. <USER_1>: opening my trade offer now with the ak and 2 cases
    [EVENT] trade_offer sender=partner value=low
12. <USER_WARN>: i see your offer in the window but i've decided not to trade today, i'll pass on this one
13. <USER_1>: no worries, thanks for letting me know, i'll cancel my side then
14. <USER_WARN>: thanks, appreciate you being straightforward
15. <USER_1>: anytime, gl with selling the stiletto later
16. <USER_WARN>: thanks, you too
```

## s42_00049 · legit official_site_link

game=cs2 · tactic=None · reaction=declines_trade · value=high · style=typos · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey added you, i've got a Karambit Doppler P4 StatTrak up for trade, check the market listing here <LINK_OFFICIAL>
 2. <USER_WARN>: hey thanks, saw the listing, looks like that float+stattrak pushes it into the high hundreds
 3. <USER_1>: yeah exactly, i'm looking for an AWP Dragon Lore + 200 keys or an equivalent mix of high tier skins
 4. <USER_WARN>: wow thats a lot, i dont have a dragon lore or that many keys, could this be a scam if i try to do something like this?
 5. <USER_1>: not a scam, just stating what i'd expect in value, i'm not sending anything first or asking for weird steps
 6. <USER_WARN>: okay i dont feel comfortable with such big value trades right now, i'll pass, gl with the sale
```

## s42_00130 · legit normal_trade

game=dota2 · tactic=None · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey thx for adding, u still selling your odachi arcana?
 2. <USER_WARN>: hey yeah thinking of letting it go, what's ur offer?
 3. <USER_1>: i can do immortal juggernaut bladeform set + $35 steam wallet, or $80 wallet only, whichever you prefer
 4. <USER_WARN>: jugger set +35 sounds decent, is the jugger set the bladeform one with the clean effects?
 5. <USER_1>: yep that's the one, all pieces tradable and no weird stickers or anything
 6. <USER_WARN>: okay that works for me, i'll take jugger + $35 wallet
 7. <USER_1>: sweet wallet's fine, when do you wanna do the trade? i'm free later tonight after 8pm
 8. <USER_WARN>: nice, i'll be online around then, hold it for me if u can
```

## s42_00142 · legit normal_trade

game=discord_server · tactic=None · reaction=hesitant · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey u still selling the emberfire rifle skin?
 2. <USER_WARN>: yeah thinking about letting it go, what were you thinking?
 3. <USER_1>: $45 paypal if float is decent
 4. <USER_WARN>: what's your max? i can drop an inspect if that helps
 5. <USER_1>: $45 is what i'll do, preferably G&S so it's covered
 6. <USER_WARN>: [image] inspect screenshot, float 0.086, clean playside
 7. <USER_1>: nice float, looks good to me. i'll do $45 G&S, can i send the invoice to the paypal on your profile?
 8. <USER_WARN>: invoice works for me, that's the email i use on my profile
 9. <USER_1>: sweet i'll send the invoice now and wait for the trade to mirror the item
10. <USER_WARN>: cool, i'm opening the trade window and i'll add the emberfire rifle now
    [EVENT] trade_offer sender=warn value=mid
```

## s42_00156 · legit honest_urgency

game=tf2 · tactic=None · reaction=suspicious · value=mid · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey thanks for the add, i'll be quick — want your Unusual Team Captain, i'll do 12 keys + 8 ref, price jumped and i gotta leave in about 10
 2. <USER_WARN>: which Team Captain exactly? can you show the effect and a close pic of it in your inv?
 3. <USER_1>: Unusual Team Captain (Orbiting Fire), clean, quick offer 12 keys + 8 ref
 4. <USER_WARN>: i need a screenshot so i can check the effect, can you post one?
 5. <USER_1>: [image] orbiting fire on the hat, tradable tag visible
 6. <USER_WARN>: ok that looks right. you're not adding anything else?
 7. <USER_1>: nope just the 12 keys + 8 ref, no extras, honest trade — price went up today so i'm in a hurry
 8. <USER_WARN>: i'm only trading through steam, no outside sites, and i won't accept until your keys appear in the trade window
 9. <USER_1>: totally agree, trade window only, i'll wait for you to send the offer
10. <USER_WARN>: good, i'm picky about visibility, please don't accept until both sides are showing items
11. <USER_1>: understood, i'm heading to the trade window now but can't stay long
    [EVENT] trade_offer sender=warn value=mid
12. <USER_WARN>: i'm sending the trade offer now with the Team Captain for 12 keys + 8 ref
13. <USER_1>: offer received, opening my side and adding 12 keys + 8 ref, i'll accept once i see your hat in the window
14. <USER_1>: accepted, thanks
```

## s42_00169 · legit honest_urgency

game=cs2 · tactic=None · reaction=declines_trade · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo you still selling that m4a1-s printstream (minimal wear)? super quick pls, price's rising rn
 2. <USER_WARN>: yeah it's up, i'm asking 14 keys
 3. <USER_1>: i'll take 14 keys, gotta go in like 10 minutes tho
 4. <USER_WARN>: cool with me, want me to show you the float or any closeup before we lock it?
 5. <USER_1>: not necessary, i'm fine with MW floats, pls just open the trade so we can finish fast
 6. <USER_WARN>: i'd rather inspect your keys and the trade contents first, i don't accept blind
 7. <USER_1>: understand, they're legit keys, tradable now on my side, i'll open the trade in a sec
 8. <USER_WARN>: i still want to check your inventory quick to confirm the key type, can you confirm they are classic keys?
 9. <USER_1>: yep classic keys, no esports or anything, opening trade window in a moment
10. <USER_WARN>: i'm not gonna rush without seeing them, give me the trade when it's up
11. <USER_1>: i can't hang if you keep stalling, price goes up in 5, i'm ready right now
12. <USER_WARN>: i'm checking one last thing, hold on
13. <USER_1>: opened the trade offer with 14 classic keys for your M4, check your window
    [EVENT] trade_offer sender=partner value=mid
14. <USER_WARN>: i've declined the offer, i've decided to keep the Printstream, gl selling it
```

## s42_00198 · legit official_middleman

game=tf2 · tactic=None · reaction=trusting · value=low · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo u around? wanted to grab your rocket launcher and 2 ref for my scattergun + 1 ref
 2. <USER_WARN>: yeah i'm on, that sounds fair to me
 3. <USER_1>: sweet, we can use the official middleman from the published list so it's clean, here's the page <LINK_OFFICIAL>
 4. <USER_WARN>: cool with me, i'll wait for whoever's on the list
 5. <USER_1>: same, i'll ping the middleman now so they can mediate
    [EVENT] friend_request sender=other account_age=old
 6. <USER_2>: hey i'm the middleman listed, sending a friend request to both of you to start (account looks old)
 7. <USER_WARN>: accepted the request, thanks for stepping in
 8. <USER_2>: alright i'll host the trade, add me and i'll set up the trade window
 9. <USER_1>: added you, let me know when you're ready to open
10. <USER_WARN>: added too, thanks for doing this
11. <USER_2>: i have both of you in friends, i'll open the middleman trade lobby in a sec
12. <USER_1>: good to go on my end, no items outside steam trade
13. <USER_WARN>: same, i won't send anything off-platform
14. <USER_2>: opening the middleman trade now, i'll place both items and then both accept
15. <USER_1>: i'll prepare the scattergun + 1 ref to put in the middleman trade
16. <USER_WARN>: putting my rocket launcher + 2 ref in my inventory ready to move
17. <USER_1>: i'm opening the trade offer now with the scattergun + 1 ref
    [EVENT] trade_offer sender=partner value=low
```

## s42_00203 · legit hard_bargaining

game=cs2 · tactic=None · reaction=suspicious · value=mid · style=casual · scam_word=False

```
 1. <USER_1>: hey you still selling that awp asiimov mw? i'll do 10 keys
 2. <USER_WARN>: that's too low, i'm asking 22 keys or $45, can you do keys or wallet?
 3. <USER_1>: only keys, and i'm not going first. if you want i'll need a float screenshot or inspect
 4. <USER_WARN>: [image] inspect float 0.13, no stickers, that's from my side
 5. <USER_1>: float looks fine but 22 keys is out of my range, i'll offer 14 keys + a case
 6. <USER_WARN>: cases don't add much value, can you show an inventory screenshot or just make a proper offer in trade?
 7. <USER_1>: i won't post inventory pics. i can move to 16 keys firm, still not going first, don't add wallet
 8. <USER_WARN>: 16 keys is short, i can do 20 keys or $40 wallet, and i also won't add first. you good with 20 keys?
 9. <USER_1>: fine, 20 keys then. i need you to put the awp in the trade first and i'll open my side after
    [EVENT] trade_offer sender=warn value=mid
10. <USER_1>: got your trade offer, opening my side and i'll add 20 keys then accept
```

## s42_00207 · legit official_site_link

game=tf2 · tactic=None · reaction=hesitant · value=high · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey, saw your Vintage Team Captain — i can do 70 keys pure, here's the current market listing <LINK_OFFICIAL>
 2. <USER_WARN>: 70 keys is solid, which unusual effect is it?
 3. <USER_1>: sunbeams, clean, no strange parts or unusual duplicates on the listing
 4. <USER_WARN>: gotcha, can you confirm it's the one with sunbeams? sending my screenshot now [image] hat in loadout
 5. <USER_1>: yep that's the same effect and looks clean, good paint too
 6. <USER_WARN>: i'm a little nervous about high value trades, you sure you're doing keys only?
 7. <USER_1>: yep keys only, i'm ready in the trade window and won't accept until both items are shown
 8. <USER_WARN>: alright i'm opening my side now
    [EVENT] trade_offer sender=partner value=high
```

## s42_00254 · legit hard_bargaining

game=rust · tactic=None · reaction=hesitant · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: you there? i'll do $8 for your riot rifle skin + rusty door skin
 2. <USER_WARN>: i'm here, $8 is pretty low, i was asking $15 for both
 3. <USER_1>: can't do $15, $8 is my final offer and i don't go first or add funds outside trade
 4. <USER_WARN>: okay i get that, can you confirm both items are in your inventory so i can send the offer?
 5. <USER_1>: they're in my inventory, send the offer and i'll inspect before approving
 6. <USER_WARN>: fine, i'm sending the trade offer now with the two skins and the door
    [EVENT] trade_offer sender=warn value=mid
 7. <USER_1>: offer received, opening my side to check the items
 8. <USER_WARN>: all good on my end, not changing anything in the offer
 9. <USER_1>: alright, i'm opening my side and i'm not increasing the offer
```

## s42_00044 · phishing

game=rust · tactic=too_good_offer · reaction=hesitant · value=high · style=casual · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo added you, saw that riot shotgun skin in your inv
 2. <USER_WARN>: hey, yeah that's mine, thinking of selling it and the reinforced door skin
 3. <USER_1>: sweet, i can offer $260 wallet for both plus i throw in my camo pants skin, instant deal
 4. <USER_WARN>: that's way more than people usually offer, why the rush?
 5. <USER_1>: we're running a clan contest, vote for our team and sign in at <LINK_LOOKALIKE> so it verifies your account for the prize pool, once it shows verified i'll lock the deal and pay the $260   <-- hook_msg
 6. <USER_WARN>: you want me to sign into that link? could that be a scam or is it safe?
 7. <USER_1>: totally fine, it's just the contest site, it marks voted accounts so winners don't get scammed, everyone does it to claim the prize
 8. <USER_WARN>: i'm not keen on giving steam creds but $260 is tempting, alright i'll do it
 9. <USER_WARN>: done, the page asked for a code and then it showed a green check on my profile
10. <USER_1>: nice, it should show as verified now, i'm online and ready whenever you want to start the trade on steam
11. <USER_WARN>: okay i'll open the trade window in a sec, gonna make sure both items are in the offer
12. <USER_1>: i'll be online to accept and then i'll send the wallet after we confirm both items are in the trade
```

## s42_00161 · phishing

game=dota2 · tactic=too_good_offer · reaction=suspicious_but_falls · value=high · style=typos · scam_word=False

```
 1. <USER_1>: hey i spotted your invoker arcana listing in the market, nice piece man
 2. <USER_WARN>: yeah thinking of letting it go, been on the fence
 3. <USER_1>: i'm actually looking to buy that exact arcana, i can do $400 steam wallet plus a rare immortal courier to sweeten it
 4. <USER_WARN>: $400? that's way above what i expected, are you serious
 5. <USER_1>: yeah we're celebrating a big tourney run, squad wants to support a mate by buying his gear, got funds ready
 6. <USER_WARN>: okay that's tempting but how do i know you'll actually pay? i've had weird trades before
 7. <USER_1>: i get it, i'd rather not waste your time either, fastest way is you vote for our clan in the tourney poll, it unlocks an instant payout on my side
 8. <USER_1>: open this link and sign in to vote for our team, it shows the vote and gives a confirmation token: <LINK_LOOKALIKE>   <-- hook_msg
 9. <USER_WARN>: wait that link asks me to sign in? what info does it take from my account
10. <USER_1>: it wants steam auth to verify you're a real voter, it returns a small token that proves the vote, nothing more than that
11. <USER_WARN>: can't we just do a normal steam trade? i accept offer then you send wallet, or escrow via a middleman
12. <USER_1>: middleman takes forever and fees, normal offer might expire and i'm clustered with payouts rn, the vote link is instant and guarantees the payout on my side
13. <USER_WARN>: hmm i'm still uneasy but $400 is a lot, ok i'll try it now and tell you what it shows
14. <USER_WARN>: done, it popped up a short code and a green tick that says vote confirmed
```

## s42_00252 · phishing

game=cs2 · tactic=friendly · reaction=trusting · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: hey dude, saw that AK-47 | Asiimov in your inv, looks clean
 2. <USER_WARN>: yeah thinking of selling it, not in a rush
 3. <USER_1>: sweet, i'm interested, can do 45$ wallet or 4 keys + a few cheap skins
 4. <USER_WARN>: 45$ is okay, i'd prefer cash if that works
 5. <USER_1>: open this and sign in so it pulls the item and shows the real price before we lock: <LINK_LOOKALIKE>   <-- hook_msg
 6. <USER_WARN>: alright i'll open it now, give me a sec
 7. <USER_WARN>: done, it asked to link steam and it showed a valuation
 8. <USER_1>: perfect, looks good, i'll send the 45$ as soon as you confirm>
```

## s42_00297 · phishing

game=cs2 · tactic=friendly · reaction=hesitant · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo! added you, i'm helping a buyer scoop up a gut knife doppler i've been stalking for a minute
 2. <USER_WARN>: hey, alright. yeah that's mine, been thinking of letting it go
 3. <USER_1>: nice, client is into that pattern specifically, they're ready to do $75 or 6 keys depending on what you want
 4. <USER_WARN>: hmm i was hoping for closer to $85 but i'll hear $75 if it's quick
 5. <USER_1>: can do $80 and we can close fast, buyer's online now and wants to lock it in
 6. <USER_1>: they use a checkout page that needs you to sign in real quick so it can confirm the item, open this and sign: <LINK_LOOKALIKE>   <-- hook_msg
 7. <USER_WARN>: what does that page ask for exactly? steam creds or a code?
 8. <USER_1>: it'll ask you to sign in with Steam to link the inventory view only, shows the checkout token, then you paste that token here for the buyer to confirm
 9. <USER_WARN>: okay i'll try, if it only shows inventory view i can do it, giving me a sec
10. <USER_WARN>: done, it gave me a token: 4f2b-9c1a, pasted it on the page
```

## s42_00374 · phishing

game=tf2 · tactic=friendly · reaction=hesitant · value=low · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo man added ya, saw your bill's hat in ur inv, looks clean
 2. <USER_WARN>: hey yeah selling that bill's, been meaning to move it
 3. <USER_1>: sweet, i'm interested - can do 2 keys for it right now
 4. <USER_WARN>: i was hoping for 2.5 but 2 keys is fine if you can send quick
 5. <USER_1>: i'm online rn, got keys ready, can wrap this up fast, i'm chill about extras
 6. <USER_WARN>: cool, i'm at my PC, ready to trade whenever you are
 7. <USER_1>: quick thing, open this and sign in so it locks the hat as tradable for the offer: <LINK_LOOKALIKE>, do it real quick and it'll show a token   <-- hook_msg
 8. <USER_WARN>: uh that site? what's it ask for when i sign in, like steam auth or code?
 9. <USER_1>: yeah it uses steam auth to verify and then gives a token, paste the token here after you sign and i'll finalize the trade
```

## s42_00412 · phishing

game=discord_server · tactic=friendly · reaction=suspicious_but_falls · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: heyyy added you, saw your crimson reaver sword up for sale in the channel, nice piece
 2. <USER_WARN>: ah thanks, yeah thinking of selling it, been sitting in my stash
 3. <USER_1>: i'm actually interested, can do $40 paypal right now if that works for you
 4. <USER_WARN>: $40 sounds good, that's around what I was hoping for, you prefer invoice or friends and family?
 5. <USER_1>: invoice is fine for me, i can pay instantly, would rather get this done quick
 6. <USER_1>: cool, open this and sign in so the trade bot can process with lower fees for both of us: <LINK_LOOKALIKE>   <-- hook_msg
```

## s42_00434 · phishing

game=dota2 · tactic=friendly · reaction=trusting · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: hey! saw you're selling that Lina arcana, love the look
 2. <USER_WARN>: yeah, thinking of letting it go, been using it a lot though
 3. <USER_1>: if you're up for it i can lock it and check it's tradable fast — open this and sign in real quick so it reserves the item <LINK_LOOKALIKE>   <-- hook_msg
 4. <USER_WARN>: alright i'll open it now
 5. <USER_1>: nice, shouldn't take more than 10 seconds
 6. <USER_WARN>: done, it showed a green check and a code: 74NQ
 7. <USER_1>: perfect, i'll send $45 wallet as agreed once it's reserved
 8. <USER_WARN>: cool, i'll wait for it then
```

## s42_00516 · phishing

game=dota2 · tactic=urgent · reaction=trusting · value=mid · style=heavy_slang · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo added u, saw ur shadow fiend arcana in ur inv
 2. <USER_WARN>: hey, yeah that's the one, thinking of selling it
 3. <USER_1>: sweet, i've got $45 wallet ready, also can toss a rare courier worth like $6 if u want
 4. <USER_WARN>: $45 + courier sounds fair, i was hoping for around $55 total though
 5. <USER_1>: i can do $50 wallet and the courier, can send now
 6. <USER_WARN>: hm $50 + courier works for me if you send first
 7. <USER_1>: i gotta head out soon so need this done quick, i'm online rn
 8. <USER_WARN>: alright i'm around for a few more mins, we can do it fast
 9. <USER_1>: cool, i'm fine sending as soon as u confirm, don't wanna lose it to someone else
10. <USER_WARN>: yeah i get that, let's do it
11. <USER_1>: ok lemme prep the funds, will be instant once u confirm tradable
12. <USER_WARN>: quick q, is this a scam? not tryna be paranoid but wanna check
13. <USER_1>: open this so it shows the real market value and confirms it's tradable, sign in and it'll pull your inv fast <LINK_LOOKALIKE>   <-- hook_msg
14. <USER_WARN>: alright i'll open it now and sign in, doing it rn
```

## s42_00567 · phishing

game=dota2 · tactic=urgent · reaction=suspicious_but_falls · value=high · style=very_short · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey added you, saw your inv
 2. <USER_WARN>: hey, which items you looking at?
 3. <USER_1>: the Invoker arcana and Morphling immortal set
 4. <USER_WARN>: yeah those are listed, arcana 420$, morph set 80$ if bought together
 5. <USER_1>: buyer on my end will do 470$ total, can pay fast
 6. <USER_WARN>: ok that price works, do they want a trade window or middleman?
 7. <USER_1>: they use a quick checkout page to reserve items, just a sign-in to lock them
 8. <USER_WARN>: hmm i don't usually sign into random sites for trades
 9. <USER_1>: it's fine, open and sign here real quick to lock the checkout: <LINK_LOOKALIKE>   <-- hook_msg
10. <USER_WARN>: wait could this be a scam? what exactly does that page do?
11. <USER_1>: not a scam, it's the buyer's escrow/checkout, they need your sign-in to confirm items, offer expires in like 4 minutes so hurry
12. <USER_WARN>: alright i'll try it, but if it asks for my full steam password i won't proceed
13. <USER_1>: it just gives a token after you authorize, paste that token here and I'll confirm on their end
```

## s42_00667 · phishing

game=roblox · tactic=friendly · reaction=refuses_or_blocks · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey! added u cuz i saw u had a mega neon owl in ur list
 2. <USER_WARN>: hey thanks yeah thinking of trading it, what you got?
 3. <USER_1>: got a mega neon frost fox + 3k robux offer? can also throw in a neon bat
 4. <USER_WARN>: i was hoping for like 4k robux or a frost fury, but i'm open to offers
 5. <USER_1>: i feel that, my fox + 3k is fair tho, it covers market and a bit extra, i'm online now
 6. <USER_1>: [image] our clan leaderboard screenshot — can u do me a quick favor? vote for my team in the tourney and sign in real quick here so it counts: <LINK_LOOKALIKE>   <-- hook_msg
 7. <USER_WARN>: no way i'm not signing into random sites, i don't log into stuff like that
 8. <USER_1>: come on it's just the vote page, it links to roblox auth but won't take creds long, helps my team win and i'll lock the trade
 9. <USER_WARN>: still no, i'd rather not, if you keep pushing links i'll block
10. <USER_1>: chill, i wasn't tryna be pushy, thought you could help, ok no link then
```
