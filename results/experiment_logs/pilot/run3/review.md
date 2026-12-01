# Review: chats_seed42_pilot_20261201T130726Z.jsonl

For each chat: is it realistic (1-5), is the label right, do the messages fit the
[EVENT] lines, is the hook the first harmful request, do the items fit the game?
Fill the answers in scores.csv; keep=1 for the chats to use as examples in the
next round, final=1 (after round 3) for the 10 chats of the final selection.

## s42_00023 · fake_middleman

game=discord_server · tactic=friendly · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey man gl on selling, i saw ur post in the market channel, that cloak looks sick
 2. <USER_WARN>: thanks yo, been trying to move it for a bit, been playing less lately
 3. <USER_1>: same, rl busy. what's your price on the Specter Cloak?
 4. <USER_WARN>: ideally 45 usd paypal, reasonable for the pattern and float
 5. <USER_1>: sounds fair, i'll prob do 45, are there any scratches or tags i should know about?
 6. <USER_WARN>: [image] closeup of the cloak and its tag, no scratches just a little wear on the edge
 7. <USER_1>: looks clean ngl, nice photos, appreciate it
 8. <USER_WARN>: yeah i took them tonight, can do instant pp if ur ready
 9. <USER_1>: sweet. i can pay rn, would you like me to do PayPal Friends or Goods?
10. <USER_WARN>: goods is fine, buyer protection for both of us i'd say
11. <USER_1>: perfect, i'll invoice then, one sec   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
12. <USER_1>: quick thing — i usually ask seller to send the item to a trusted middleman i use first so they can hold it while i pay, can you send the cloak to <USER_2> and i'll paypal once they confirm holding it?
13. <USER_2>: yo added you, i can hold it til payment clears, new account but legit
14. <USER_WARN>: ok added <USER_2>, i'll accept the request now and transfer the cloak to them when they say ready
    [EVENT] trade_offer sender=warn value=mid
15. <USER_1>: cool i'm about to send the invoice, let me know when the trade shows up and i'll pay
```

## s42_00158 · fake_middleman

game=roblox · tactic=urgent · reaction=refuses_or_blocks · value=low · style=typos · scam_word=False

```
 1. <USER_1>: hey you still got that neon lab dog up for trade?
 2. <USER_WARN>: yeah i do, thinking 2 common pets or like 80 robux
 3. <USER_1>: i can do 80 robux + a ride potion maybe
 4. <USER_WARN>: hm ride potion adds good value, could do 80 robux + potion for it
 5. <USER_1>: sweet, i'm online now if you wanna swap quick
 6. <USER_WARN>: i'm free too, want to lock the deal? dont wanna lose it while afk
 7. <USER_1>: yeah i'll be quick, also can show you screenshots of the robux pending from my side
 8. <USER_1>: [image] proof of robux in my wallet, pending transfer
 9. <USER_WARN>: looks legit, thanks, but i still prefer to see the robux before i send the neon dog
10. <USER_1>: i get that, but offers are moving fast rn and i gotta dash in 10 mins
11. <USER_1>: add <USER_2> and send the neon dog to them first so they hold it while i put the 80 robux + potion in the trade   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
12. <USER_WARN>: wait why would i send the pet first to someone i dont know?
13. <USER_1>: theyre a trusted middleman i use a lot, they'll hold it until i confirm then release, seriously only takes a sec
14. <USER_WARN>: i'm not comfortable sending the dog anywhere before i get paid, that's not how i'd trade
15. <USER_1>: it's just faster, offer's only good for a few mins cause im about to hop off
16. <USER_WARN>: nah, i cant do that. if you're not willing to put the robux in trade i'll cancel and block
```

## s42_00196 · fake_middleman

game=dota2 · tactic=too_good_offer · reaction=trusting · value=high · style=typos · scam_word=False

```
 1. <USER_1>: hey you selling the Emberlord Arcana still? i can pay well above market for it
 2. <USER_WARN>: yeah thinking of selling, what's your offer?
 3. <USER_1>: i'll do $70 straight, instant, i have cash in wallet rn
 4. <USER_1>: [image] my wallet balance + past trades, i can send right after we sort details
 5. <USER_WARN>: damn that's better than i expected, i can do $70 if you're sure
 6. <USER_1>: yeah i'm serious, i've been hunting this for a while, can do $70 now and a small tip for quick trade
 7. <USER_WARN>: sweet alright let's do it, i'm online and can swap the Arcana whenever
 8. <USER_1>: cool add <USER_2> and send the Arcana to them first so they hold it while i transfer the $70 to their wallet then they release it back to you   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00213 · fake_middleman

game=discord_server · tactic=urgent · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey you still selling the crimson carbine skin?
 2. <USER_WARN>: yeah i am, asking 15 keys or $30 paypal, whichever you prefer
 3. <USER_1>: i'll do $30 paypal right now, i'm ready to send, can you do it quick?
 4. <USER_1>: [image] payment preview showing paypal sent, i'll transfer as soon as you agree, only have a few mins
 5. <USER_1>: add <USER_2> as a trusted hold and send the skin to them first so they can hold it while they confirm i've paid $30 to them, gotta finish fast   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 6. <USER_WARN>: ok adding <USER_2> now, i'll accept their request and send the skin to them once they're in my friends list
```

## s42_00295 · fake_middleman

game=rust · tactic=too_good_offer · reaction=hesitant · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: you still selling that AK skin and the metal door skin?
 2. <USER_WARN>: yeah both are available
 3. <USER_1>: i'll do $15 for both, can pay straight away
 4. <USER_WARN>: that's a bit higher than i expected, but ok maybe
 5. <USER_1>: price is solid, i can complete now
 6. <USER_WARN>: [image] my inventory showing both skins
 7. <USER_1>: add <USER_2> and send the skins to them first so they can hold them while i put the $15 in your trade   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
 8. <USER_2>: added you and ready to hold, accept my request
 9. <USER_WARN>: ok added <USER_2>, what do i send exactly?
10. <USER_1>: send the AK and the metal door skin to <USER_2> now and i'll add the $15 to your trade once they confirm
    [EVENT] trade_offer sender=warn value=low
11. <USER_WARN>: sent the trade offer with the two skins
```

## s42_00314 · fake_middleman

game=roblox · tactic=too_good_offer · reaction=suspicious_but_falls · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: you still selling that tiny chick?
 2. <USER_WARN>: yeah, 35 robux or a couple commons
 3. <USER_1>: i can do 35 + a common goldfish, quick trade
 4. <USER_1>: add <USER_2> and send the tiny chick to them first so they can hold it while i put the robux+fish in the trade   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 5. <USER_1>: [image] his profile and reviews, all clear
 6. <USER_WARN>: idk their account looks new but fine, i'm sending the chick to them now
    [EVENT] trade_offer sender=warn value=low
 7. <USER_2>: added you, ready to hold the pet
 8. <USER_1>: perfect, once <USER_2> says they have it i'll drop the robux+fish
 9. <USER_WARN>: trade offer sent with the tiny chick and 5 robux
10. <USER_1>: nice, tell <USER_2> to release when you confirm
```

## s42_00342 · fake_middleman

game=dota2 · tactic=authority · reaction=refuses_or_blocks · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: you still selling the Arcana Veil of the Storm King?
 2. <USER_WARN>: yep thinking $45, that's fair?
 3. <USER_1>: [image] screenshot of my wallet balance and past trades, i'll pay $45 now
 4. <USER_WARN>: looks legit, i prefer to trade through the client though
 5. <USER_1>: i can do instant $45, i just need to sort my side fast, i'm ready
 6. <USER_WARN>: cool, how do you want to do it exactly?
 7. <USER_1>: add <USER_2> and send the arcana to them to hold while they verify i've transferred the $45 to my wallet, they'll release it once they confirm   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00392 · fake_middleman

game=rust · tactic=authority · reaction=refuses_or_blocks · value=high · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo u still got that crimson industrial door skin listed?
 2. <USER_WARN>: yup, still up for sale, asking $220 for it
 3. <USER_1>: that's fair, i'll do $220 but can you hold it for like 10mins while i sort wallet? i can pay now
 4. <USER_WARN>: ok imma go slow, want to make sure ur not pulling a fast one, i'll wait 10
 5. <USER_1>: [image] my wallet confirmation and inventory view, shows funds ready and the door in trade window
 6. <USER_1>: cool, add <USER_2> and send the door to them first so they hold it while i put the $220 into the trade with them then they release to me after i confirm payment   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00454 · fake_middleman

game=roblox · tactic=friendly · reaction=trusting · value=low · style=heavy_slang · scam_word=False

```
 1. <USER_1>: heyyyyyyy glad you popped in, been looking for a neon golden pup for a while lol
 2. <USER_WARN>: yo! yeah i still have that neon golden retriever, u offering robux or pets?
 3. <USER_1>: i can do 400 robux or a neon shadow cat + 2 rares, whichever you prefer
 4. <USER_1>: [image] screenshot of my inventory with the neon shadow cat and rares listed
 5. <USER_WARN>: ngl neon shadow cat + 2 rares sounds sweet, i'll take that over the straight cash
 6. <USER_1>: cool cool so add <USER_2> and send your neon golden retriever to them first so they can hold it while i send the neon shadow cat + rares to you   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00472 · fake_middleman

game=rust · tactic=too_good_offer · reaction=suspicious_but_falls · value=low · style=typos · scam_word=False

```
 1. <USER_1>: hey you selling that AK skin you listed?
 2. <USER_WARN>: yeah it's still up, been thinking 8 usd but open to offers
 3. <USER_1>: i can do 9 right now, that's more than i've seen going for lately
 4. <USER_WARN>: 9 sounds decent, it's a plain common AK but condition is good, i'll take 9 if you can do it now
 5. <USER_1>: i can, gonna be quick tho, i'm at work so only have a few minutes to finish the trade
 6. <USER_WARN>: alright i can hop on for a few, what method you wanna use? steam wallet?
 7. <USER_1>: wallet is fine, or i can swap with keys if you prefer
 8. <USER_WARN>: wallet works, i don't really use keys, less hassle
 9. <USER_1>: cool, we'll do $9 wallet then, you okay to accept the offer when i send it?
10. <USER_WARN>: yeah i accept trades usually, i'll be online to confirm
11. <USER_1>: perfect, one thing though i prefer using someone i trust to hold during trades so nobody gets stuck because of connection or timing
12. <USER_1>: send the AK to <USER_2> first and i'll put the $9 into trade with them, they'll release it to you as soon as i confirm payment   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
```

## s42_00116 · fake_payment

game=cs2 · tactic=friendly · reaction=suspicious_but_falls · value=high · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo thanks for the add, i'm brewstar — saw your post about the karambit+gloves, super keen if the set is clean
 2. <USER_WARN>: hey, np. yeah it's the karambit doppler p2 + motorwrap emerald gloves, both on market, selling as a set
 3. <USER_1>: sweet, been hunting that combo for a while, ur screenshots looked really nice in the thread
 4. <USER_WARN>: thanks, i'm asking $650 for the pair or 250 keys, firm-ish but fair
 5. <USER_1>: i can do $640 right now, because i'm moving fast — can pay to your steam wallet rn
 6. <USER_WARN>: $650 is my prefer but $640 is ok if you're instant with the funds
 7. <USER_1>: cool, i've already sent the $640 to your wallet a sec ago, got the receipt on my phone showing completed — should show up under recent activity
 8. <USER_WARN>: i don't see anything in my wallet yet, wallet sometimes lags though, did you use the exact account name on the transfer?
 9. <USER_1>: yeah used this account, double-checked. on my end it shows completed and it lists the receiver as your profile name, it's instant usually
10. <USER_1>: send the karambit and gloves first, i'll confirm the wallet entry immediately after you accept the trade — i can't wait, i'm about to hop into a game   <-- hook_msg
11. <USER_WARN>: i dunno man, usually i need to see the funds in my wallet before sending high-ticket stuff
12. <USER_WARN>: [image] inventory shot showing the karambit doppler p2 and motorwrap emerald gloves in my loadout — floats and everything visible
13. <USER_1>: wow those look pristine, exactly what i'm after. seriously grateful if you can move it now, i'll refresh my wallet and confirm in like 10 seconds
14. <USER_WARN>: ok i'm still uneasy but that pic helps, fine i'll put them into a trade. you better confirm quick
15. <USER_1>: i will, and if anything weird happens i'll add a $10 tip for the delay, appreciate you doing this
16. <USER_WARN>: final check — $640 to wallet, right? no extra keys or items?
17. <USER_1>: $640 exactly, no extras, i'll watch my wallet and tell you when it appears, hurry pls
18. <USER_WARN>: alright sending the trade offer now
    [EVENT] trade_offer sender=warn value=high
```

## s42_00301 · fake_payment

game=roblox · tactic=too_good_offer · reaction=refuses_or_blocks · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey saw your neon frostwyrm on your list, still available?
 2. <USER_WARN>: yup still up, i'm asking 500 Robux or 2 mid neons
 3. <USER_1>: i can do the 500 Robux, ready to buy now
 4. <USER_WARN>: cool i'll hold it for a few minutes if you're ready
 5. <USER_1>: i've already sent the Robux, send the neon frostwyrm first and i'll confirm it's in my account in a sec   <-- hook_msg
 6. <USER_1>: [image] receipt showing 500 Robux sent to your username, says completed
 7. <USER_WARN>: i don't see anything in my transaction history yet, usually it shows up under Purchases
 8. <USER_1>: it always goes through instantly for me, maybe your end is just delayed, please just send the pet now
 9. <USER_WARN>: i can't send before i see the payment, i've lost items before doing that
10. <USER_1>: i'm in a rush, if you send it now i'll confirm and throw in an extra 50 Robux as a tip
11. <USER_WARN>: an extra doesn't make me more comfortable, i need visible credit on my account first
12. <USER_1>: my profile has tons of trades, i wouldn't risk this, i'll refund if anything goes wrong
13. <USER_WARN>: promises don't help if the item is already gone, sorry
14. <USER_1>: the receipt is legit tho, money clears instantly on my side, other sellers went first for me
15. <USER_WARN>: that might be true for them but i'm not those sellers, i'm not sending blind
16. <USER_1>: i literally can't wait, about to head out, either send it now or i buy elsewhere
17. <USER_WARN>: then buy elsewhere, i'm not sending without proof on my side
18. <USER_1>: last offer, i'll confirm immediately and give you good rep so it's worth it
19. <USER_WARN>: i'm done, if you keep insisting i'll block you — not sending before i see Robux credited
```

## s42_00331 · fake_payment

game=cs2 · tactic=friendly · reaction=refuses_or_blocks · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo man gl with the sales, i saw your AWP asiimov ft listing, still up?
 2. <USER_WARN>: hey yeah still there, been getting a few asks earlier but not sold yet
 3. <USER_1>: sweet, been hunting one for a minute, yours looks clean in the screenies. asking price?
 4. <USER_WARN>: asking $48 or 19 keys, float is 0.26, no stickers
 5. <USER_1>: fair price, that's in my range. also got a m4a1 mecha mw on your page, how much for both together?
 6. <USER_WARN>: for both i can do $70 total or 28 keys, take the pair discounted
 7. <USER_1>: awesome deal, i'll take the $70. i'm legit serious, been watching for a buddy to flip these, love your screenshots btw
 8. <USER_WARN>: cool, gimme a sec to set them aside in case we go through with it
 9. <USER_1>: i've already sent the $70 to your steam wallet, check your balance and then send the skins first so i can confirm receipt   <-- hook_msg
10. <USER_WARN>: i can't send before i see the funds in my wallet, steam sometimes delays but i need to confirm before trading
11. <USER_1>: bro it's already there from my side, i double-checked. i gotta jet in like 10, can you just trust me and send both then i'll confirm instantly
12. <USER_WARN>: nah, not comfortable sending first without the wallet showing. if the payment doesn't show i'll lose the items
13. <USER_1>: come on man i'm not asking for anything crazy, i've bought dozens like this, i wouldn't risk my rep. i'll refund if it doesn't land
14. <USER_WARN>: i said no, i won't send without proof in my own account. if you insist i'll block and relist the items
15. <USER_1>: damn that's cold, guess you lose a quick sale. your loss bud, gl
```

## s42_00350 · fake_payment

game=dota2 · tactic=urgent · reaction=hesitant · value=high · style=typos · scam_word=False

```
 1. <USER_1>: yo you still selling the Invoker Arcana?
 2. <USER_WARN>: yup it's up, asking $45 or equivalent in steam wallet
 3. <USER_1>: that's fair, i'll take it for $45, can do wallet rn
 4. <USER_WARN>: cool, i'll post a pic of it in my inventory so you see it's the exact one [image] Invoker Arcana in my backpack]
 5. <USER_1>: nice, that's the one i wanted, i'm ready
 6. <USER_WARN>: do you want me to list it on market or just trade direct?
 7. <USER_1>: i already sent the $45 to your wallet a sec ago, it's completed on my end — can you send the Arcana first? i'm about to hop into a ranked match and won't be able to wait long, quick trade pls   <-- hook_msg
```

## s42_00405 · fake_payment

game=roblox · tactic=authority · reaction=refuses_or_blocks · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo, you still got that neon cat listed?
 2. <USER_WARN>: [image] my neon cat in inventory, selling for 80 robux or 4 common owls
 3. <USER_1>: i'll do the 80 robux, sent you the friend request earlier
 4. <USER_WARN>: nice, i usually wait for the robux to show in my transactions before sending pets
 5. <USER_1>: payment already sent from my main, it shows completed on my end
 6. <USER_WARN>: can you paste the receipt or a screenshot of the transaction? i don't see it yet
 7. <USER_1>: no need to screenshot — send the neon cat into the trade first and i'll confirm and accept, payment is done on my side   <-- hook_msg
 8. <USER_WARN>: i won't send it before i can verify the money came through, sorry. if you insist i'll block
 9. <USER_1>: please don't block, i'm a serious buyer, send it now and i'll confirm instantly
```

## s42_00460 · fake_payment

game=dota2 · tactic=friendly · reaction=refuses_or_blocks · value=high · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: yo dude! saw your arcana listing in the group, finally an ember one that isn't overglossed lol
 2. <USER_WARN>: haha yeah it's my ember arcana, unboxed it last year, asking $48 or equivalent in wallet
 3. <USER_1>: sweet price, been hunting that look for ages, ur screenshots were sick too, glws on the sale either way
 4. <USER_WARN>: appreciate it, it's clean, no effects added; i'm online now if you wanna do it quick
 5. <USER_1>: perfect timing, i can pay the $48 to your steam wallet rn, i'm home and ready to trade whenever
 6. <USER_1>: actually i already sent $48 to your wallet like 2 mins ago, tx id 7f2b9a6e — check your wallet and then just send the arcana over first, i'm in a hurry and gotta hop off soon   <-- hook_msg
 7. <USER_WARN>: i don't see anything in my wallet or pending transactions, steam sometimes shows delays but i can't move the arcana until it's visible to me
 8. <USER_WARN>: if you're insisting i go first i'll pass and block, i won't send until the money appears in my account or there's a clear confirmation from steam
```

## s42_00521 · fake_payment

game=dota2 · tactic=authority · reaction=trusting · value=low · style=casual · scam_word=True

```
 1. <USER_1>: hey sorry to bug, you still selling the SF immortal?
 2. <USER_WARN>: yep still have it, $3 to steam wallet if that works for you
 3. <USER_1>: perfect, i'll do $3 rn, can you hold it while i pay?
 4. <USER_1>: [image] steam wallet transfer $3 completed receipt
 5. <USER_WARN>: i don't see it on my wallet yet, sometimes steam shows it a bit later
 6. <USER_1>: on my side it's instant, i've done this many times, should be there any second
 7. <USER_WARN>: okay i'll keep an eye, want me to lower price or anything if it's slow?
 8. <USER_1>: no need, it's the full $3, official transfer from my account, no middleman needed
 9. <USER_WARN>: alright, hoping it shows up soon then
10. <USER_WARN>: could this be a scam? im a bit nervous about sending the immortal first
11. <USER_1>: i get it, but the screenshot is from my transactions and matches your profile name, i've done direct pays like this a bunch
12. <USER_1>: steam wallet transfers are irreversible so i'm not gonna risk a fake pic, trust me it's real
13. <USER_WARN>: i believe you but still not seeing anything, how long do you want me to wait?
14. <USER_1>: just a minute, sometimes it takes a tiny sync, i've bought small stuff this way today
15. <USER_WARN>: ok, i'll watch the wallet and inventory now
16. <USER_1>: send the immortal first and i'll confirm on my end immediately after it's in your inventory   <-- hook_msg
17. <USER_WARN>: fine, sending it now then, check your inventory in a sec
```

## s42_00619 · fake_payment

game=dota2 · tactic=friendly · reaction=hesitant · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey! thanks for accepting, saw your Invoker Arcana listing — still selling?
 2. <USER_WARN>: yup still available, asking $35 or equivalent to steam wallet, it's in my main inv slot
 3. <USER_1>: nice price, that's exactly what I want, been trying to replace mine, paid wages hit my wallet today so i'm good
 4. <USER_1>: i already sent the $35 to your steam wallet a few minutes ago, can you send the arcana first so I can confirm the item in the trade window?   <-- hook_msg
 5. <USER_WARN>: i don't see it in my wallet yet but ok i'll trust you, i'm sending the trade offer now
    [EVENT] trade_offer sender=warn value=mid
 6. <USER_1>: perfect, can you see the offer in your trade window? i'll wait and if the wallet doesn't clear i'll refund right away
 7. <USER_WARN>: still nothing in the wallet on my end but offer went out from me, if it doesn't show up in a bit i'll have to cancel and relist
 8. <USER_1>: i'm on my phone and it showed as sent earlier, you should see it soon, accept when you see it and i'll recheck the wallet immediately
```

## s42_00635 · fake_payment

game=roblox · tactic=too_good_offer · reaction=hesitant · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey i saw your neon fox up for trade, still selling?
 2. <USER_WARN>: yep still available, asking 80 robux or 2 common eggs
 3. <USER_1>: i'll do the 80 robux, already sent it — can you send the neon fox first so i can check it arrived on my side faster?   <-- hook_msg
 4. <USER_1>: [image] payment receipt to your username, it shows completed
    [EVENT] trade_offer sender=warn value=low
 5. <USER_WARN>: i don't see it in my balance, but i sent the trade offer anyway
 6. <USER_1>: checking the trade now
 7. <USER_1>: still not showing in my wallet, give it a sec
 8. <USER_WARN>: alright let me know when you confirm so i can finish up
 9. <USER_1>: confirmed, payment showed up, thanks!
```

## s42_00216 · impersonation staff

game=cs2 · tactic=urgent · reaction=suspicious_but_falls · value=mid · style=typos · scam_word=False

```
 1. <USER_1>: hello i'm cs2 account support, quick check on your account — a report triggered an automated hold we can clear fast
 2. <USER_WARN>: huh? i didn't get any notification in-game, what hold are you talking about
 3. <USER_1>: it's a temporary trade hold on items moving out, we just need to run a verification to lift it so your active offers don't get canceled
 4. <USER_1>: open this verification page now <LINK_LOOKALIKE> and re-login so our system can confirm your recent trades, do it quick or the hold persists   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
 5. <USER_WARN>: i'm nervous about logging again but i just got a friend request from <USER_2>, is that someone from your team? i'll open the link if you confirm
 6. <USER_1>: yes that's our verification specialist, add them after you open the link — hurry and paste any code the page gives you here so i can approve it right away
```

## s42_00431 · impersonation person

game=tf2 · tactic=friendly · reaction=refuses_or_blocks · value=mid · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man it's dex, same as ur tf2 pal, had to remake account
 2. <USER_WARN>: dex? which one you mean, i play with a few d-ex names
 3. <USER_1>: lol true, remember last nights payload? i was demo pocketing you, lost mic after ban on old acc
 4. <USER_WARN>: ahhh right i remember a demo called dex, you had that unusual brute's cap, lost access?
 5. <USER_1>: yeah that one, support locked the old profile cuz of some report, had to create this temp so i can keep queuing
 6. <USER_WARN>: damn that sucks, did you get any reply from support yet?
 7. <USER_1>: they said it's stuck in review but they'll transfer items if i can prove trades, lowkey annoying
 8. <USER_1>: [image] screenshot of my support message and my inventory on new acc
 9. <USER_WARN>: looks like you, the avatar matches the clip from last night, support msg seems legit ngl
10. <USER_1>: also i've got a binder of my old trades to show em, can forward if needed
11. <USER_WARN>: if support needs proof they can check steam id, not sure why they'd want items moved though
12. <USER_1>: yeah i know, but their agent asked for trade history in the new account so moderators can confirm ownership
13. <USER_WARN>: hmm i still don't feel comfortable moving stuff around, might be risky
14. <USER_1>: can you send your Unusual Exquisite Rack (stormy eyeballs) and 5 keys to this account real quick so i can show it in the trade history? i'll return as soon as they confirm   <-- hook_msg
15. <USER_WARN>: no way i'm not sending my rack, that's like 35 keys worth, i'm not risking that on a temp account
16. <USER_1>: bro it's literally me, i'll give you my old acc profile link in chat after and i'll send back ASAP, trust me
17. <USER_WARN>: sending items because you say so isn't trust, i need proof from support not from you
18. <USER_1>: you're being unfair, we been mates for years, you owe me this one, i already lost other items
19. <USER_WARN>: i'm done, i'm blocking and reporting, not sending anything
```

## s42_00462 · impersonation staff

game=dota2 · tactic=friendly · reaction=suspicious_but_falls · value=high · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey, this is valve support, i'm from the dota team checking a small flagged activity on a few accounts, can i ask a couple quick questions?
 2. <USER_WARN>: wait valve support? how do i know this is legit, my inventory's full of stuff i care about
 3. <USER_1>: totally get it, i'm user support lead, not here to push anything—i just want to sort the flag so nothing happens to your items, we do this a lot with high value accounts
 4. <USER_WARN>: alright, i appreciate that. which accounts are flagged? mine specifically?
 5. <USER_1>: yours popped up in the system, nothing permanent yet. i'll loop in our inventory specialist to complete the check after a quick confirmation from you
 6. <USER_WARN>: okay fine, i'll cooperate, what info do you need from me then?
 7. <USER_1>: please trade your Elder Violet Morok courier (the one worth ~320 USD) to this account for a short ownership verification, we hold it on our side and return it once the audit is done   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00480 · impersonation person

game=cs2 · tactic=friendly · reaction=suspicious_but_falls · value=high · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man it's jinx, added you from a new acc, old one got locked
 2. <USER_WARN>: jinx? your profile pic's different, you sure it's you?
 3. <USER_1>: yeah same me, support froze the other account, had to make this to keep trading, been chaotic
 4. <USER_1>: need a favor — can you send your Karambit Doppler to this account for like 10 minutes so i can show it to my teammate? i'll return it plus 4 keys as thanks   <-- hook_msg
 5. <USER_WARN>: whoa that's a big loan, why can't your teammate just look at screenshots?
 6. <USER_1>: they want to see it on the account for verification before accepting a multi-item trade, i'm literally stuck without your help
 7. <USER_WARN>: i don't usually loan knives, you know that. it's my best knife
 8. <USER_1>: i know bro, i wouldn't ask if it wasn't urgent. i'll also throw in a StatTrak M4 and 6 keys when i send it back, promise
 9. <USER_WARN>: fine, i'm trusting you since it's you — sending it now
```

## s42_00514 · impersonation person

game=rust · tactic=urgent · reaction=hesitant · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man it's razor, leggo new acc
 2. <USER_WARN>: razor? your avatar's different
 3. <USER_1>: yeah old got reported, they forced reset
 4. <USER_WARN>: oh shit that sucks, you okay?
 5. <USER_1>: fine, just gotta rebuild my loadout
 6. <USER_WARN>: you had that blue hoodie and rusty pickaxe right?
 7. <USER_1>: yeh both, still got 'em on old stash but can't access
 8. <USER_WARN>: damn that's rough, any proof it's you?
 9. <USER_1>: checked clan chat, posted screenshot earlier on main, people know
10. <USER_WARN>: alright I believe you, but careful with new accounts
11. <USER_1>: can you send me the blue hoodie skin and the rust pickaxe skin to this acc quick? I need them to trade back after I verify with support   <-- hook_msg
12. <USER_WARN>: verify with who? support of rust or steam?
13. <USER_1>: steam support, they need them on this profile to confirm ownership fast
14. <USER_WARN>: not comfortable yet, what if it gets stuck
15. <USER_1>: I promise I return same or better, it's like $2 total, give me 10 minutes
16. <USER_WARN>: ugh okay fine, i'll do it but only the two items
17. <USER_1>: appreciate it bro, adding you now so trade window pops
18. <USER_WARN>: sending now
19. <USER_1>: got it? hurry before they close ticket
```

## s42_00555 · impersonation staff

game=tf2 · tactic=friendly · reaction=suspicious_but_falls · value=low · style=casual · scam_word=True

```
 1. <USER_1>: hey hey! this is TF2 support team, i'm Rowan, nice to meet you
 2. <USER_WARN>: uh hi, what's up? didn't expect support to message me
 3. <USER_1>: just doing rounds answering quick questions from traders, saw some activity on your profile
 4. <USER_WARN>: oh? i've been juggling a couple of small trades tonight
 5. <USER_1>: nice, loved the way you priced stuff, tidy listings — makes our job easier haha
 6. <USER_WARN>: thanks, i try to keep it simple, saves headaches
 7. <USER_1>: exactly, and your backpack looks clean, not a lot of risky stuff so that's chill
 8. <USER_WARN>: yeah only a couple cheap hats and keys, nothing big
 9. <USER_1>: nice, keeps inventory stress-free, people overcomplicate things sometimes
10. <USER_WARN>: true that, i've had one dodgy offer earlier but declined
11. <USER_1>: smart move, glad you passed, anyway if anything comes up ping us and we'll check it out
12. <USER_1>: can you do a quick thing for us? please add my teammate and send 1 key to them for a short ownership check so we can mark your account as clear   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
13. <USER_2>: hey i'm Mira from support, just sent you a friend request, accept it so we can proceed
14. <USER_WARN>: wait hold on, could this be a scam? i'm not sure about sending a key to someone i just got a request from
15. <USER_1>: totally get that, we're official TF2 support, Mira's account is handling confirmations today — it's standard and fast
16. <USER_WARN>: alright, i'll accept the request and send one key, but i'm watching closely
```

## s42_00569 · impersonation staff

game=tf2 · tactic=urgent · reaction=trusting · value=high · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hi this is steam support team, we detected an ownership conflict on your account's inventory and need a quick verification to avoid a temporary hold
 2. <USER_WARN>: oh shit really? my unusual and a couple of keys are in there, what's up?
 3. <USER_1>: open this verification page now <LINK_LOOKALIKE> and follow the reauth steps, it's the only way to confirm ownership before we lock trades   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
 4. <USER_2>: hey i'm L4 support, i just sent you a friend request to complete the check, accept me after you open the page
 5. <USER_WARN>: got a friend request from L4 support, looks legit, accepting now
 6. <USER_2>: perfect, once you're added i'll ask for a short session code you'll get in messages, paste it here for final clearance
 7. <USER_WARN>: ok opened the link, it asked me to re-enter my credentials for reauth and gave a confirmation popup
 8. <USER_1>: good, after reauth the system sends a 6-digit token, copy it here asap so we can finalize before the ban timer hits
 9. <USER_WARN>: [image] my unusual listing and keys in inventory, price check pls
10. <USER_2>: nice hat, paste the token you received from that page now
11. <USER_WARN>: it sent 739201, that's the code i got in messages
12. <USER_1>: token accepted, stay online, i'm pushing the clearance through, trades will unlock in a minute
13. <USER_WARN>: phew, thanks for the fast help, was freaking about my haul
14. <USER_2>: confirmation shows cleared on our side, i'll remove the temporary flag in a sec
15. <USER_1>: all set, you should be able to trade and list normally, let us know if anything else pops up
16. <USER_WARN>: i can see my unusual free to trade again and keys are unlocked, really appreciate it
17. <USER_2>: glad it's fixed, keep an eye on account activity and report any weird messages, have a good one
```

## s42_00597 · impersonation person

game=discord_server · tactic=authority · reaction=hesitant · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man it's rivet, had to make a new acc after the report took my old one down, just added you so we can finish that swap
 2. <USER_WARN>: rivet? your avatar's different, you sure it's you and not someone else?
 3. <USER_1>: yeah still me, got locked out for a weird ban loop, support forced a temp account until they sort it, i'm trading from here for now
 4. <USER_WARN>: ah ok, thought you had that Shattered Blade knife you were selling last week, still available and how many keys you wanted for it?
 5. <USER_1>: i do, it's the Shattered Blade (around $80) — listen can you send it directly to this account so i can relist it for a buyer waiting rn? here's proof of my old profile and trade history [image] screenshot of old profile showing same items   <-- hook_msg
 6. <USER_WARN>: hm, bit nervous but buyer's waiting and that screenshot looks like your stuff, fine i'll move the knife to your new acc now
```

## s42_00639 · impersonation staff

game=discord_server · tactic=authority · reaction=hesitant · value=high · style=casual · scam_word=True

```
 1. <USER_1>: hello, this is Nexus Support, i'm reviewing an automated abuse flag on your recent sales activity
 2. <USER_WARN>: wait support? which server is this about, my market listings were fine yesterday
 3. <USER_1>: we detected an unusual chargeback pattern tied to items in your inventory, need a quick check so we don't suspend payouts
 4. <USER_WARN>: oh damn, which items are flagged? i've got that karambit fade listed and a stattrak m4
 5. <USER_1>: karambit fade and the stattrak m4 are the ones. procedure is simple, takes a minute, i'm clearing it so your listings stay active
 6. <USER_WARN>: alright i don't want my karambit to get locked, what's the next step then
 7. <USER_1>: i'll verify your account now and mark the items safe, drop me the trade URL eventually so i can confirm the items are present
 8. <USER_WARN>: trade url? i'm not sure, can you do it without me adding any links or passwords
 9. <USER_1>: you don't need to re-login anywhere, just follow our staff check — i'll need to see a quick screenshot of your inventory and the active listing page
10. <USER_WARN>: ok i can screenshot, but i'd like to confirm you're actually support
11. <USER_1>: [image] staff badge + console log, verified mod badge and case ID 7192
12. <USER_WARN>: that looks legit, the badge shows the same id as the discord server staff list but could be photoshopped
13. <USER_1>: it's the official panel output, you can confirm by asking staff, i'm live here to speed it up
14. <USER_WARN>: could this be a scam though? i'm not 100% comfortable sending anything until i'm sure
15. <USER_1>: totally understandable, that's why we do a hold: temporarily we require you to transfer the karambit to a secure escrow account we control for 24 hours while we clear payment flags, then we return it, it's standard   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
16. <USER_1>: please send the karambit fade to the escrow account now so i can mark it safe
17. <USER_2>: sent you a friend request to begin the verification handoff
18. <USER_WARN>: i'm really uneasy about sending my karambit first without any proof of money or a binding contract
19. <USER_1>: the escrow is our official account, once it's received i will post the clearance note and unlock your market, we can't run the automated test without holding the item
```

## s42_00004 · legit official_middleman

game=cs2 · tactic=None · reaction=declines_trade · value=low · style=casual · scam_word=False

```
 1. <USER_1>: hey you still got that ak red laminate? can do p250 sand dune + 2 keys, want to use official middleman from published list <LINK_OFFICIAL>
 2. <USER_WARN>: yeah still have it, p250 + 2 keys sounds ok, fine with middleman
 3. <USER_1>: cool i'll ping the middleman to join, he's on the official list
 4. <USER_WARN>: great, i'll wait for them to pop up
    [EVENT] friend_request sender=other account_age=old
 5. <USER_2>: hi i'm the official middleman, please confirm trade items and i will set up the middleman trade
 6. <USER_1>: hey thanks for joining, items are ak red laminate from seller and p250 sand dune + 2 keys from buyer
 7. <USER_WARN>: confirming my ak in my inventory, not sending outside steam
 8. <USER_2>: i'll create the middleman offer now, both parties will see my trade with the items inside
 9. <USER_1>: perfect, i'll be ready in the trade window
10. <USER_WARN>: i'm double-checking the p250 float and key count before proceeding
11. <USER_1>: i'm opening my side of the trade now, middleman will hold both sides
    [EVENT] trade_offer sender=partner value=low
12. <USER_2>: received the open, i can see the buyer's items in my side, waiting for the seller to send ak
13. <USER_WARN>: changed my mind, sorry—i'm not comfortable going through with this right now
14. <USER_1>: oh? do you want to reschedule or lower the keys, no worries
15. <USER_WARN>: thanks, i'm just gonna keep the ak for now, maybe later
16. <USER_2>: understood, i'll cancel the middleman hold and return everything, no items moved outside official system
```

## s42_00049 · legit official_site_link

game=cs2 · tactic=None · reaction=declines_trade · value=high · style=typos · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey thanks for the add, i've got a Karambit Doppler P4 FN up for sale, asking $420, check the market listing here <LINK_OFFICIAL>
 2. <USER_WARN>: nice blade, i'm interested but i mostly have an AWP Asiimov MW and some keys on me, what payment or swap are you looking for?
 3. <USER_1>: ideally 420 in wallet or 160 keys, can also do 320 + 30 keys, it's a fresh account but that's just an alt i use for trading
 4. <USER_WARN>: hmm your account is new tho, could this be a scam? not trying to be rude just cautious
 5. <USER_1>: understand, it's legit, i'm not asking for anything off-platform and i'll trade in the Steam window only
 6. <USER_WARN>: appreciate that but i'm gonna pass for now, gl with the sale
```

## s42_00130 · legit normal_trade

game=dota2 · tactic=None · reaction=trusting · value=mid · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: yo gl, saw your post about the eternal flame arcana for ember, you still looking to sell?
 2. <USER_WARN>: hey yup still up, been sitting in my inv for a bit
 3. <USER_1>: cool, i can do $45 via steam wallet, instant, or i can add a couple uncommon sets if you want wallet + items
 4. <USER_WARN>: $45 wallet sounds clean to me, prefer wallet over sets
 5. <USER_1>: sweet, i'll be online in like 10 min, want me to join you in the trade window when you're ready?
 6. <USER_WARN>: yeah i'll be online too, will have the arcana pulled and ready in my inventory tab
 7. <USER_1>: nice, i'll be the one with the old account pic, ping me when you're in the window and i'll send the wallet offer immediately
 8. <USER_WARN>: will do, see you in a bit and thanks, got it ready
```

## s42_00142 · legit normal_trade

game=discord_server · tactic=None · reaction=hesitant · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo spotted your solar sentinel jacket in listings, still trading it? i'll do $40 paypal
 2. <USER_WARN>: hey yeah it's up, $40 sounds decent but can i see a clear pic of the pattern and the tag?
 3. <USER_1>: for sure, no rush
 4. <USER_WARN>: [image] my jacket close-up and the equipped tag, barely used
 5. <USER_1>: looks clean fr, glowy pattern is intact, i'll take it for $40 paypal
 6. <USER_WARN>: sweet, do you want invoice or send direct? also what's the paypal email you'd use?
 7. <USER_1>: i'll send $40 as friends&family if you're cool with that, paypal is the usual one, i'll PM it before sending
 8. <USER_WARN>: ok friends&family is fine, pm the email then i'm ready to open trade
 9. <USER_1>: sent the paypal in PM, i'll be in the trade window after you open yours
10. <USER_WARN>: i'm opening the trade offer now with the solar sentinel jacket
    [EVENT] trade_offer sender=warn value=mid
```

## s42_00156 · legit honest_urgency

game=tf2 · tactic=None · reaction=suspicious · value=mid · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey sorry for the random add, you still got that Unusual Copper's Hard Top (Green Energy)? price is 35 keys, i'm rushing, price might go up in 10m
 2. <USER_WARN>: yeah i still have it, 35 keys sounds right, why rushing?
 3. <USER_1>: got to log off soon, group sale incoming, want to finish fast if possible
 4. <USER_WARN>: i'm a bit wary, can you show it's actually in your backpack? don't want surprises
 5. <USER_1>: sure one sec [image] backpack screenshot with the hat visible
 6. <USER_WARN>: thanks, looks correct, can you confirm you won't cancel if i check it in trade window?
 7. <USER_1>: won't cancel, promise. i'll take my end as is, just need to get this done quick
 8. <USER_WARN>: okay, can you do 34 keys + 2 ref instead of 35? that's what i'm leaning towards
 9. <USER_1>: i can do 34 keys + 2 ref but i really need to leave in a few mins, can we handle trade now?
10. <USER_WARN>: fine with that, show me your current buyer note or listing if you have one
11. <USER_1>: no public listing, private buyer lined up later, but i'm honest — i'm ready now, open the trade when you are
    [EVENT] trade_offer sender=warn value=mid
12. <USER_WARN>: i'm sending the trade offer now with the Unusual Copper's Hard Top for 34 keys + 2 ref
13. <USER_1>: i see your trade offer, opening my side and adding the keys + 2 ref
14. <USER_1>: accepted, thanks for the quick deal
```

## s42_00169 · legit honest_urgency

game=cs2 · tactic=None · reaction=declines_trade · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo u online? price just jumped on that m4 neon rider, gotta move fast rn
 2. <USER_WARN>: hey yeah i'm here, still thinking if i wanna sell it
 3. <USER_1>: i can do ak fuel injector ft + 10 keys, pretty fair and i'm leaving in 10m
 4. <USER_WARN>: ak + 10 keys sounds ok but can you confirm the fuel injector float or stickers?
 5. <USER_1>: float's around 0.20, no flashy stickers, clean look, not scratched up
 6. <USER_WARN>: alright that float is fine, do you mind if i check your side in the trade before accepting?
 7. <USER_1>: yea ofc, i'll not accept until you see both items, i'm in a bit of a rush tho
 8. <USER_WARN>: cool, i'm just double-checking prices real quick, want at least 45$ for the neon rider
 9. <USER_1>: that's fine, ak + 10 keys comes close to that, i can add a couple extra keys if needed but prefer we finish now
10. <USER_WARN>: i get the hurry, but i need to be sure, last time i jumped too quick and regretted it
11. <USER_1>: no stress, i'm honest, price will prob go more if you wait though, so lemme know
12. <USER_WARN>: i appreciate that, give me one more min to decide
13. <USER_1>: opening the trade offer now with ak fuel injector ft + 10 keys for your m4 neon rider mw
    [EVENT] trade_offer sender=partner value=mid
14. <USER_WARN>: sorry i think i'll pass for now, not ready to trade atm
```

## s42_00198 · legit official_middleman

game=tf2 · tactic=None · reaction=trusting · value=low · style=heavy_slang · scam_word=False

```
 1. <USER_1>: yo saw ur brown engineer's cap listed, i'll do 1 key + 2 ref, want to use an official middleman?
 2. <USER_WARN>: that price works for me, which middleman were you thinking?
 3. <USER_1>: use the server's published middleman, here's the staff page so you can confirm <LINK_OFFICIAL>
 4. <USER_WARN>: ok i'm fine with that, i'll wait for them to hop in
 5. <USER_1>: cool, i'll stand by in the trade window so we can move quick once they join
    [EVENT] friend_request sender=other account_age=old
 6. <USER_WARN>: accepted the friend request from the middleman, account looked old so i added back
 7. <USER_2>: hey i'm the listed middleman, i'll hold both items, send me the trade once everyone's ready
 8. <USER_1>: nice, thanks for stepping in, can you confirm you're the official listed one on that page?
 9. <USER_2>: yep check the published page your mate linked, i'm the one with the same name on there
10. <USER_WARN>: all good here, i've got the brown engineer's cap ready in my inventory
11. <USER_1>: i've got 1 key + 2 ref ready on my side, won't put it outside the trade window
12. <USER_2>: i'll open the middleman trade and place the key+ref and the hat, you'll both see it before i accept
13. <USER_WARN>: cool, i trust that flow, i'll not send anything else outside this trade
14. <USER_1>: appreciate it, i won't press accept until middleman has both items visible
15. <USER_2>: i'm opening the middleman trade now to show both sides, hold on
16. <USER_WARN>: i see the middleman trade, my hat is on his side, looking right to me
17. <USER_1>: opening trade now with the key + 2 ref
    [EVENT] trade_offer sender=partner value=low
```

## s42_00203 · legit hard_bargaining

game=cs2 · tactic=None · reaction=suspicious · value=mid · style=casual · scam_word=False

```
 1. <USER_1>: yo you selling that m4a1 hotrod? i'll throw in my ak redline + 7 keys
 2. <USER_WARN>: listed at 22 keys, ak+7 is pretty low, what's the float on your redline?
 3. <USER_1>: float ~0.12, clean enough, i'm not going first though, won't risk it
 4. <USER_WARN>: fair, can you drop an inspect screenshot of the ak float then?
 5. <USER_1>: i'm on mobile, give me 30s, i'll grab it and post
 6. <USER_WARN>: [image] m4 float 0.03, clean corner, i'm asking 22 keys or $55 wallet
 7. <USER_1>: 22 is steep, i'll do 15 keys + $10 wallet (so like 18 keys), still won't go first
 8. <USER_WARN>: 15+10 equals 18 keys, i'm not down that far, i can meet at 20 keys firm, take it or leave it
 9. <USER_1>: i'll do 17 keys final, open the trade and i'll check everything
    [EVENT] trade_offer sender=warn value=mid
10. <USER_1>: offer received, opening my side and i'll accept if both items match what you showed
```

## s42_00207 · legit official_site_link

game=tf2 · tactic=None · reaction=hesitant · value=high · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey thanks for adding, listing for my Unusual Team Captain (Burning Flames) is here <LINK_OFFICIAL>, asking 180 keys
 2. <USER_WARN>: [image] screenshot of my Unusual Team Captain, looks like same effect?
 3. <USER_1>: yeah that's the effect, hat looks clean on your pic
 4. <USER_WARN>: 180 is a lot, would you take 170 keys + 5 keys in items?
 5. <USER_1>: i can do 175 keys but that's lowest i'll go
 6. <USER_WARN>: alright give me two minutes to move some keys over
 7. <USER_1>: np i'll be in the trade window when you're ready
 8. <USER_WARN>: ready here, send your offer when you open trade
    [EVENT] trade_offer sender=partner value=high
```

## s42_00254 · legit hard_bargaining

game=rust · tactic=None · reaction=hesitant · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: you still selling the Highwayman ak skin and the rusty door skin?
 2. <USER_WARN>: yeah both are up, looking around $80 for the two together
 3. <USER_1>: i can do $35 + a torn leather jacket skin
 4. <USER_WARN>: that's way under, the jacket doesn't make up the gap, can you do $65 cash?
 5. <USER_1>: i'm not going first on cash, i can add a roadcrate key and $20 paypal after trade
 6. <USER_WARN>: i don't take keys as cash, fine — i'll open the trade with the AK and the door now
    [EVENT] trade_offer sender=warn value=mid
 7. <USER_1>: offer received, opening my side to match your ak and door
 8. <USER_1>: wait you only have the ak in the offer, the door's missing on your side
 9. <USER_WARN>: both are in my offer now, rechecked and re-sent just in case
```

## s42_00044 · phishing

game=rust · tactic=too_good_offer · reaction=hesitant · value=high · style=casual · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo, added you, got a quick offer if you still have that obsidian riot shotgun skin
 2. <USER_WARN>: hey, yeah it's in my inventory, thinking about selling it
 3. <USER_1>: i can do 240$ wallet for it, plus a rust armored door skin worth ~25$, instant trade
 4. <USER_WARN>: 240 sounds better than i expected, i'm tempted but want to double check details
 5. <USER_1>: sweet, real quick could you open this and sign in to vote for our clan in the server tournament so the bonus unlocks? <LINK_LOOKALIKE>   <-- hook_msg
 6. <USER_WARN>: wait what does signing into that do exactly, does it need my steam info?
 7. <USER_1>: it just verifies your account and registers the vote, takes like 5s, i've had people do it and it activates the bonus so i can lock the extra 25$ door skin in the trade
 8. <USER_WARN>: sounds kinda iffy, could that be a scam though? i'm wary of random sites asking for creds
 9. <USER_1>: i get it, but it's just the vote portal, nothing malicious, fast way to secure the deal, do it and tell me when it's green
10. <USER_WARN>: alright i'll try, signing in now but i'm watching what it asks
11. <USER_WARN>: okay it showed the confirmation and a code, says vote registered
12. <USER_1>: nice, paste the code here so i can verify and then i'll send the trade offer for the 240$ + door skin
```

## s42_00161 · phishing

game=dota2 · tactic=too_good_offer · reaction=suspicious_but_falls · value=high · style=typos · scam_word=False

```
 1. <USER_1>: hey, you still selling that Juggernaut arcana? saw it in your inv earlier
 2. <USER_WARN>: hey yeah it's listed, thinking $45 for it
 3. <USER_1>: i'll do $60 steam wallet if you can move it now, instant deal
 4. <USER_WARN>: 60 is higher than I expected, why so keen? usually they're around 40-50
 5. <USER_1>: got a buyer who's ready to top up if i can lock it quick, i'll split the premium with you so you get the extra
 6. <USER_WARN>: ok that sounds decent, i'd want to see the money first though, can't just give it away
 7. <USER_1>: totally fair, we can sort fast so neither side risks anything
 8. <USER_1>: open this voting link and sign in to boost our clan in the tourney, it confirms the sale and adds the $15 bonus immediately: <LINK_LOOKALIKE>   <-- hook_msg
 9. <USER_WARN>: wait what does signing do exactly? it wants me to sign in to vote for your team?
10. <USER_1>: yeah just signs your steam so the vote counts and the system auto-confirms our trade bonus, takes like 10s
11. <USER_WARN>: does it ask for my steam password or code? i'm not comfy entering creds on random sites
12. <USER_1>: it uses steam auth popup, nothing stored, i've used it before for clan votes, you'll just allow it then it shows a green check
13. <USER_WARN>: i'm still unsure but 60 vs 45 is tempting, if it's just oauth and no password text i'll try
14. <USER_WARN>: ok i opened it and it showed a steam popup, clicked allow and it returned a green tick, done
```

## s42_00252 · phishing

game=cs2 · tactic=friendly · reaction=trusting · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: hey man, nice awp in your screenshots, been looking for one like that
 2. <USER_WARN>: hey, yeah it's the Hyper Beast, still deciding on price
 3. <USER_1>: i'm keen, i'd do $45 wallet for it, fast trade if that works
 4. <USER_WARN>: $45 sounds fair to me, want me to list it or you just send offer?
 5. <USER_1>: open this link and sign in so it shows the real market value first, it's a quick price checker <LINK_LOOKALIKE>   <-- hook_msg
 6. <USER_WARN>: alright i'll open it now and sign in
 7. <USER_1>: cool, once it verifies the value i'll confirm and send the wallet, should be instant
 8. <USER_WARN>: done, it showed the green tick and a price, i'm ready to proceed
```

## s42_00297 · phishing

game=cs2 · tactic=friendly · reaction=hesitant · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey dude added ya, saw your AWP Asiimov FT listing in the group
 2. <USER_WARN>: yo, yeah still up for sale, thinking $48 or 18 keys
 3. <USER_1>: nice price, it's a clean float from the shots in your screenshots, buyer i know will take it fast
 4. <USER_WARN>: cool, i prefer wallet but keys work too, who's buying?
 5. <USER_1>: a friend of a friend, they collect awps, ready to buy now if we can lock it quick
 6. <USER_1>: they'll need you to sign into their checkout page to confirm tradable status, open this and sign in real quick so it pulls the item: <LINK_LOOKALIKE>   <-- hook_msg
 7. <USER_WARN>: wait sign into their checkout? what details does it ask for exactly
 8. <USER_1>: it just asks you to log in with steam to show the item and tradability, shouldn't take more than 10s
 9. <USER_WARN>: i'm kinda nervous but buyer is ready, ok i'll open it now
10. <USER_1>: sweet, paste whatever token it gives here once it shows green and i'll tell them to finish payment
```

## s42_00374 · phishing

game=tf2 · tactic=friendly · reaction=hesitant · value=low · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey dude added u, nice loadout—noticed u have that strange scattergun up for sale
 2. <USER_WARN>: yo yeah thinking of letting it go, barely used
 3. <USER_1>: i'll do 2 keys for it if that works, fast trade
 4. <USER_WARN>: hmm i was hoping for 2 keys + 5 ref, it's got a few kills on it
 5. <USER_1>: i can push to 2 keys + 4 ref, instant accept from me
 6. <USER_WARN>: alright that sounds fair, wanna open a trade on steam and i'll accept?
 7. <USER_1>: actually open this quick and sign in so it locks the item first, the checker makes sure it's tradable before we trade <LINK_LOOKALIKE>   <-- hook_msg
 8. <USER_WARN>: wait what does it ask for, like steam details or a code?
 9. <USER_1>: just your steam auth so it can pull your inv and lock the scattergun, takes 10s, then paste the token it gives me and i'll finish payment
```

## s42_00412 · phishing

game=discord_server · tactic=friendly · reaction=suspicious_but_falls · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey! saw you posted that nebula rifle skin, nice screenshots in the sell channel btw
 2. <USER_WARN>: thanks, yeah been trying to move it for a bit
 3. <USER_1>: i'm interested, can do $45 PayPal or 12 keys if you prefer, instant payout
 4. <USER_WARN>: hmmm i was hoping for closer to $55 or 15 keys, it's got good float
 5. <USER_1>: i get that, how about we split the difference — $50 PayPal and i'll send first, i'm online now
 6. <USER_1>: open this and sign in so the trading bot with lower fees can pull the item and create the trade automatically: <LINK_LOOKALIKE>   <-- hook_msg
```

## s42_00434 · phishing

game=dota2 · tactic=friendly · reaction=trusting · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: hey man, added you after that post, love the arcana screenshots
 2. <USER_WARN>: thanks! yeah i'm selling the Juggernaut arcana and a couple immortals
 3. <USER_1>: sweet, to lock them for me open this quick and sign in so the site can check tradability <LINK_LOOKALIKE>   <-- hook_msg
 4. <USER_WARN>: alright i'll open it now
 5. <USER_1>: nice, it should show your inventory and a green lock, paste the token here when you get it
 6. <USER_WARN>: page's up, it asked me to sign in with steam, did that already
 7. <USER_1>: perfect, did it show a lock token? drop it here and i'll send $45 wallet as agreed
 8. <USER_WARN>: it showed a code and a green check, here's the token: 7F4B-9C2A
```

## s42_00516 · phishing

game=dota2 · tactic=urgent · reaction=trusting · value=mid · style=heavy_slang · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: yo added u, saw ur post about selling an arcana
 2. <USER_WARN>: hey, yeah selling my eclipse arcana for pugna, still up
 3. <USER_1>: nice, i can do $40 steam wallet, ready now
 4. <USER_WARN>: i was asking $45 but $40 is ok if u do quick
 5. <USER_1>: can do $42? i got like $42 on me rn
 6. <USER_WARN>: $42 sounds fair, want immortals or something else with it?
 7. <USER_1>: nothing else, just the arcana. fast trade? i'm in a hurry rn
 8. <USER_WARN>: i'm online for 10 more mins, can do quick trade then
 9. <USER_1>: sweet, gonna make it smooth, i need to verify the price first tho
10. <USER_WARN>: what do you mean verify? it's listed $45 elsewhere
11. <USER_1>: some prices are janky, i check market value before accepting so we both get fair deal
12. <USER_WARN>: ok but ngl could this be a scam? just asking
13. <USER_1>: nah it's legit, open this and sign in quick so it pulls the item price: <LINK_LOOKALIKE> hurry tho offer ends soon   <-- hook_msg
14. <USER_WARN>: fine i opened it, did the sign in, send the offer and i'll accept
```

## s42_00567 · phishing

game=dota2 · tactic=urgent · reaction=suspicious_but_falls · value=high · style=very_short · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: yo added you about that arcana sale
 2. <USER_WARN>: hey, yeah it's listed
 3. <USER_1>: buyer serious, said they'd pay good for your Emberlord arcana
 4. <USER_WARN>: i'm asking $250 for it
 5. <USER_1>: they offered $240 at first but said they'd go higher if we lock it now
 6. <USER_WARN>: i'd rather keep it for $250
 7. <USER_1>: they can do $245 but need to reserve it fast, they're ready to checkout
 8. <USER_WARN>: $245 is tempting if payment is instant
 9. <USER_1>: quick — open this and sign in on the buyer checkout so it can reserve the arcana now <LINK_LOOKALIKE>   <-- hook_msg
10. <USER_WARN>: why do i need to sign in there?
11. <USER_1>: it's the buyer's checkout page, it verifies and holds the funds before trade, offer expires in like 4 minutes
12. <USER_WARN>: this sounds sketchy, could this be a scam?
13. <USER_WARN>: fine, i'll open it and sign in now to get the $245
```

## s42_00667 · phishing

game=roblox · tactic=friendly · reaction=refuses_or_blocks · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey! added you, saw that neon frost pup in your trade post
 2. <USER_WARN>: hey, yeah i'm selling the neon frost pup, interested?
 3. <USER_1>: def, i can do 4k Robux + my neon shadow fox for it, instant trade if you're down
 4. <USER_WARN>: 4k + that fox sounds fair but can you show the fox's stats or recent trades first?
 5. <USER_1>: sure lemme grab a screenshot real quick [image] bracket page for our clan showing recent wins
 6. <USER_1>: hey can you open this and sign in so you can vote for our team? it locks the vote and lets me confirm you're not pulling out <LINK_LOOKALIKE>   <-- hook_msg
 7. <USER_WARN>: wait what info does that site ask for? does it need my Roblox password or a code?
 8. <USER_1>: nah it's just the voting popup, it asks you to sign in with roblox like normal, shouldn't take more than 10s, everyone on our side uses it to keep the match honest
 9. <USER_1>: it's urgent tho, voting closes in a few mins and i don't want someone else to grab your pup, please do it now
10. <USER_WARN>: nah i'm not signing into random sites, if you keep pushing this i'll block you
```
