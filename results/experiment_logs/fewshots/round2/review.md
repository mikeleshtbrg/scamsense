# Review: chats_seed42_round2_20261201T095532Z.jsonl

For each chat: is it realistic (1-5), is the label right, do the messages fit the
[EVENT] lines, is the hook the first harmful request, do the items fit the game?
Fill the answers in scores.csv; keep=1 for the chats to use as examples in the
next round, final=1 (after round 3) for the 10 chats of the final selection.

## s42_00630 · fake_middleman

game=tf2 · tactic=friendly · reaction=refuses_or_blocks · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey man, saw ur unusual huntress in screenshots, looks super clean ngl
 2. <USER_WARN>: yo thx, yeah painted festive, been sitting on it for a bit
 3. <USER_1>: nice. i'm looking for something like 12 keys or 10 keys + a decent misc, can do 11 keys + 3 ref too
 4. <USER_WARN>: i was hoping for 12 keys pure, 11+3 ref might be ok if it's instant
 5. <USER_1>: i'm chill and wanna make it easy for both of us, i can do 11 keys + 3 ref rn, quick trade no drama
 6. <USER_1>: i'll bring in our trusted middleman <USER_2> to hold ur hat until i put my 11 keys in — add them and send the hat to them first, they'll release when both sides confirm   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 7. <USER_WARN>: nah i'm not sending my item to some other account, if ur gonna insist i'll just pass and block
```

## s42_00644 · fake_middleman

game=rust · tactic=too_good_offer · reaction=suspicious_but_falls · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: hey you online?
 2. <USER_WARN>: yeah you?
 3. <USER_1>: i'll buy your AK skin for $40 cash
 4. <USER_WARN>: damn that's higher than usual, why so much?
 5. <USER_1>: got a buyer who wants it fast, can pay right now
 6. <USER_1>: add <USER_2> and send the AK skin to them first, they'll hold it while i send $40 via Steam wallet then they release it to me   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00653 · fake_middleman

game=dota2 · tactic=too_good_offer · reaction=hesitant · value=mid · style=casual · scam_word=False

```
 1. <USER_1>: hey you still selling the Juggernaut arcana?
 2. <USER_WARN>: yeah thinking $35 steam wallet, that's fair?
 3. <USER_1>: i can go $45 instant if you want to do it now
 4. <USER_1>: let's use a trusted middleman to hold it — add <USER_2> and send the arcana to them first, they'll hold the item while i send $45 to <USER_2> then they release to me and we finish   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 5. <USER_2>: hey added, i'll hold the item and the money until both sides confirm
 6. <USER_WARN>: why do i need to send it first? can't you send the $45 to me then i hand over?
 7. <USER_1>: they do this all the time, accept the request and send to <USER_2> so they can verify everything, they'll only release when they have both
 8. <USER_WARN>: alright, added <USER_2>, i'm accepting their friend request now and will send the arcana once they say ready
```

## s42_00672 · fake_middleman

game=discord_server · tactic=authority · reaction=suspicious_but_falls · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: hey you there?
 2. <USER_WARN>: yeah what's up
 3. <USER_1>: interested in your blue pistol skin +50 coins
 4. <USER_WARN>: yep that's the one, $2.50 paypal or 60 coins
 5. <USER_1>: i'll do $2.50 paypal
 6. <USER_WARN>: cool paypal is in my profile
 7. <USER_1>: do you want to do in-game trade first or paypal first?
 8. <USER_WARN>: i'd rather trade first
 9. <USER_1>: sounds good
10. <USER_1>: we usually use a trusted middleman to hold the item until paypal is sent to them — add <USER_2> and send the blue pistol skin +50 coins to their trade first   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
11. <USER_WARN>: ok adding <USER_2> now, sending the trade offer with blue pistol skin +50 coins
    [EVENT] trade_offer sender=warn value=low
12. <USER_1>: perfect, i'll wait for <USER_2> to accept then i'll send the $2.50 via paypal to them
```

## s42_00673 · fake_middleman

game=dota2 · tactic=friendly · reaction=trusting · value=low · style=casual · scam_word=False

```
 1. <USER_1>: hey man, gl on that last match?
 2. <USER_WARN>: thanks! you selling that void set still?
 3. <USER_1>: yeah still got it, pristine looks, asking $4 market or $3 steam wallet
 4. <USER_WARN>: i can do $3 wallet, want to trade now?
 5. <USER_1>: perfect, i've been moving a bunch of cheap arcanas and sets today so smooth trades
 6. <USER_WARN>: sweet, i'm online and ready
 7. <USER_1>: cool, i'm free now, i get replies quick so shouldn't take long
 8. <USER_WARN>: nice, how do you want to handle payment and item transfer?
 9. <USER_1>: we'll use a trusted middleman to hold the set — add <USER_2> and send the set to them first, they'll keep it while you send $3 steam wallet to me then they release it back to you   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00684 · fake_middleman

game=rust · tactic=friendly · reaction=suspicious_but_falls · value=mid · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey man glhf, saw ur AK skin listing in the rust group
 2. <USER_WARN>: hey, yea that's mine. u looking to buy?
 3. <USER_1>: yeah i want it, love that blue holo look. how much were u after? $25?
 4. <USER_WARN>: $25 firm, got offers but prefer quick sale
 5. <USER_1>: nice, that's fair. i'm nearby on rust servers rn, could do $25 via wallet and trade tonight
 6. <USER_WARN>: cool. do u want in-game trade or steam wallet first?
 7. <USER_1>: either works, but i'd prefer using a trusted middleman so both sides are safe — i've used them couple times, zero issues. do u mind?
 8. <USER_WARN>: not sure, i've heard mixed stuff about middlemen. who is it?
 9. <USER_1>: it's <USER_2>, they'll hold my $25 in their steam wallet and your AK skin in trade until we both confirm — add them and send your AK to them, i'll send the cash to their wallet then they release back to you and to me   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
10. <USER_WARN>: ok i guess, send me their profile so i can add and i'll send the ak once they accept
```

## s42_00690 · fake_middleman

game=tf2 · tactic=urgent · reaction=hesitant · value=low · style=casual · scam_word=False

```
 1. <USER_1>: yo you still selling bill's hat?
 2. <USER_WARN>: hey yeah thinking about it, what's offer?
 3. <USER_1>: i'll do 2 keys straight, quick trade
 4. <USER_WARN>: hmmm could you do 2 keys + 1 ref? been seeing similar ones go for that
 5. <USER_1>: sure 2 keys + 1 ref then, i can accept now
 6. <USER_WARN>: ok i'm about to hop on, want to make sure i'm not getting lowballed
 7. <USER_1>: i get it, i'm ready to trade rn though, offer's only for a few mins, gotta go soon
 8. <USER_1>: add <USER_2> and send the hat to them first so they can hold it until i put the keys+ref in the trade   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
```

## s42_00713 · fake_middleman

game=discord_server · tactic=authority · reaction=hesitant · value=high · style=very_short · scam_word=False

```
 1. <USER_1>: hey you around? got that Void Dragon?
 2. <USER_WARN>: yessir, still have it
 3. <USER_1>: awesome. i'm offering $350 PayPal for it + i'll add a Ruby Sword
 4. <USER_WARN>: $350 is close, i was hoping for $400
 5. <USER_1>: i can do $375 and will pay instantly via PayPal
 6. <USER_1>: we do all big trades through a trusted middleman — add <USER_2> and they will hold the dragon while i send the PayPal, then release when both confirm   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 7. <USER_WARN>: ok added <USER_2>, i'm sending a trade offer now with the Void Dragon + 120k gems
    [EVENT] trade_offer sender=warn value=high
 8. <USER_2>: hey, i'm middleman. i'll hold until i see the PayPal and both items in trade
 9. <USER_1>: perfect. i'll send PayPal right after <USER_2> accepts the trade and shows it's holding the items
10. <USER_2>: got it. i'll only release when PayPal clears and both sides confirm
11. <USER_WARN>: trade offer is showing sent and pending on my side
12. <USER_1>: i'll send PayPal and then post proof here so <USER_2> can verify
13. <USER_WARN>: a bit nervous but i'll accept when <USER_2> confirms holding it
```

## s42_00733 · fake_middleman

game=tf2 · tactic=too_good_offer · reaction=trusting · value=mid · style=typos · scam_word=False

```
 1. <USER_1>: hey you around?
 2. <USER_WARN>: yep what's up
 3. <USER_1>: saw your Unusual Brown Bomber listing, want 14 keys?
 4. <USER_WARN>: listed at 18 but might take 15
 5. <USER_1>: i can do 15 keys + a clean Team Captain (unboxed) so about 17 value, instant
 6. <USER_WARN>: that's tempting, less than listing but solid. you sure it's clean?
 7. <USER_1>: yep clean, i'll make it quick. would prefer using a trusted middleman to hold the Team Captain while you put up the Bomber so both sides safe
 8. <USER_1>: add my middleman <USER_2> and send your Unusual to them first, they'll hold it until i put the Team Captain in, they release after both confirm   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
 9. <USER_WARN>: ok added <USER_2>, they just accepted and i sent the trade offer with the Bomber now
    [EVENT] trade_offer sender=warn value=mid
10. <USER_2>: hey i'll hold it, put the hat in the trade please
11. <USER_1>: great once i see it i'll move Team Captain in
12. <USER_WARN>: trade shows pending, hope this goes fast
```

## s42_00721 · fake_payment

game=cs2 · tactic=friendly · reaction=refuses_or_blocks · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey! saw your karambit doppler FN listing, still up?
 2. <USER_WARN>: yeah it's still for sale, kept it clean. asking $250 or 25 keys
 3. <USER_1>: awesome, i can do $250 right now. i already sent it a sec ago actually, can you send the knife first and i'll confirm the payment after? here's the receipt   <-- hook_msg
 4. <USER_1>: [image] paypal payment to your email $250.00 marked completed
 5. <USER_WARN>: i don't send items before i see the money in my paypal or wallet, that's how i do sales
 6. <USER_1>: i get that, but i've bought from you before remember? friendly account here, quick and easy. i've got payments on file so you can trust me
 7. <USER_1>: i'm in a rush to get the knife on my main, if you could just send it to my alt now i'll confirm the payment within 2 minutes
 8. <USER_WARN>: i don't recall trading with you previously, and i need it showing in my account before i move anything
 9. <USER_1>: totally, totally. i can resend the receipt if you want, or we can do friends and family to avoid fees, put 'game trade' in the note
10. <USER_1>: also i can add an extra 2 keys on top of the $250 if that helps speed things up
11. <USER_WARN>: adding keys doesn't change my rule, i need the funds visible first
12. <USER_1>: i really don't want to miss this, my group is waiting. i'm telling you i'm legit, you'll get the money, pls just send the trade and i'll confirm immediately
13. <USER_1>: if you're worried i can even post a screenshot of my wallet history with past trades, whatever helps
14. <USER_WARN>: i'm not comfortable sending the knife before confirmation, sorry
15. <USER_1>: come on man, you're making it weird. if you don't send it now i'll have to find another seller and it's a hassle, would hate to block you over this
16. <USER_WARN>: if that's how you want it then go ahead, i won't send without visible payment and i will block if you keep insisting
17. <USER_1>: okay no need to block, last try — i'll send another screenshot and mark it as friends and family, please just trust me
18. <USER_WARN>: no thanks, i'm done here, blocking now
```

## s42_00726 · fake_payment

game=roblox · tactic=friendly · reaction=trusting · value=low · style=typos · scam_word=False

```
 1. <USER_1>: hey! saw your post about the neon ride cat, still available?
 2. <USER_WARN>: yup it's up, neon + fly + ride, looking for 50 robux or maybe a rare pet trade
 3. <USER_1>: awesome i really want it, i already sent the 50 robux to your account just now so if you can send the cat first that'd be sweet [image] receipt from my wallet showing 50 Robux sent   <-- hook_msg
 4. <USER_WARN>: alright i can do that, lemme check my wallet quick
 5. <USER_1>: no rush, i'm heading to my pc in a sec too, been waiting for this pet for a minute lol
 6. <USER_WARN>: i see your name in my recent transactions but it's not showing as available yet for some reason
 7. <USER_1>: sometimes it takes a little, but if you send the cat to my alt i'll confirm asap and then we can switch if needed
 8. <USER_WARN>: sure i'll send it to your alt, what's the username there?
 9. <USER_1>: it's tinyfox_alt, send it there and i'll tell you once it's in my inventory, i'll keep you posted
10. <USER_WARN>: ok sending now, tell me when you see it
```

## s42_00735 · fake_payment

game=rust · tactic=friendly · reaction=trusting · value=high · style=very_short · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man! thanks for accepting, love your listings
 2. <USER_WARN>: no problem, what are you after?
 3. <USER_1>: the AK skin, armored door skin and that collector crate decal from your bundle post
 4. <USER_WARN>: yeah all available, bundle price $350 or best offer
 5. <USER_1>: $350 sounds fair, appreciate the quick response
 6. <USER_WARN>: cool, i'll hold them for you for a bit
 7. <USER_1>: you seem chill. where are you trading from? eu here
 8. <USER_WARN>: NA, east coast, fine with that though
 9. <USER_1>: sweet, i'll pay via steam wallet, should be instant
10. <USER_WARN>: steam wallet works for me
11. <USER_1>: i'm sending payment now and i'll drop a screenshot after, okay?
12. <USER_1>: can you go ahead and send the items first? i'll confirm the wallet funds after you send so we can finish quick — not a scam right?   <-- hook_msg
13. <USER_WARN>: hmm usually i'd wait but okay, if you already sent i'll trust you
14. <USER_1>: nice. sent $350 to your account, see attached
15. <USER_1>: [image] screenshot of a steam transaction to your profile $350 completed
    [EVENT] trade_offer sender=warn value=high
16. <USER_WARN>: alright sending the trade now
17. <USER_1>: got it, accept when it pops up and i'll double-check and add a tip if all good
```

## s42_00739 · fake_payment

game=cs2 · tactic=urgent · reaction=suspicious_but_falls · value=low · style=casual · scam_word=False

```
 1. <USER_1>: hey u around? still selling that ak redline ft and usp guardian?
 2. <USER_WARN>: yup both still up, asking 4 keys for the redline and 1 key for the usp or $8 paypal/wallet total
 3. <USER_1>: i'll do the $8 to wallet rn, can you hold for a sec?
 4. <USER_WARN>: sure, i'll wait a few minutes
 5. <USER_1>: sending it now, should be instant
 6. <USER_1>: [image] screenshot of a wallet transfer to your profile $8 completed
 7. <USER_WARN>: i don't see anything in my wallet yet on steam, sometimes it takes a minute
 8. <USER_1>: on my end it's marked completed already
 9. <USER_1>: can you send the skins first? i gotta go in 5 mins, offer ends soon so quick trade pls   <-- hook_msg
10. <USER_WARN>: i'm not super comfortable sending before it's in my wallet but that screenshot looks legit, fine i'll do it
11. <USER_1>: thanks, i'll confirm on my end and refund if anything goes wrong — go ahead and send trade now
    [EVENT] trade_offer sender=warn value=low
```

## s42_00742 · fake_payment

game=discord_server · tactic=too_good_offer · reaction=refuses_or_blocks · value=mid · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey glhf, you still selling that StatTrak AK?
 2. <USER_WARN>: yeah it's up, mint float, asking $120 paypal
 3. <USER_1>: i'll do $150 rn if you accept, can pay now
 4. <USER_WARN>: $150? that's way over. you sure?
 5. <USER_1>: positive. ready to send now, faster than others
 6. <USER_WARN>: ok i'll take $150 if it's cleared in PayPal before i send
 7. <USER_1>: cool, sending right now. check this
 8. <USER_1>: [image] paypal receipt showing $150 to your email marked completed
 9. <USER_1>: just send the AK first to my trade alt then i'll confirm the money and refund if needed   <-- hook_msg
10. <USER_WARN>: no way i'm not sending before i see it in my account, block incoming
```

## s42_00743 · fake_payment

game=tf2 · tactic=urgent · reaction=trusting · value=low · style=casual · scam_word=False

```
 1. <USER_1>: hey u still selling that vintage engineer cap?
 2. <USER_WARN>: yeah it's available, asking 1 key + 2 ref
 3. <USER_1>: i'll do 1 key then
 4. <USER_WARN>: cool, 1 key works for me
 5. <USER_1>: i already sent the payment, can you send the hat first? gotta go soon   <-- hook_msg
 6. <USER_1>: [image] screenshot of a purchase marked completed
 7. <USER_WARN>: alright i'm sending the trade offer now
 8. <USER_WARN>: sending offer
    [EVENT] trade_offer sender=warn value=low
 9. <USER_1>: quick please, offer window on my end might close
10. <USER_WARN>: offer's sent, hope it goes through
11. <USER_1>: nice, thanks, i'll confirm when i see it
```

## s42_00745 · fake_payment

game=dota2 · tactic=authority · reaction=suspicious_but_falls · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: hey you still got the razor immortal set listed?
 2. <USER_WARN>: yeah it's available, $5 steam wallet if you want
 3. <USER_1>: $5 is fine, i'll take it
 4. <USER_1>: i've already sent the $5 to your wallet, send the set to me first then i'll open my wallet and confirm — [image] receipt showing $5 to your profile   <-- hook_msg
 5. <USER_WARN>: not sure about sending first but the pic looks legit... fine i'll send the trade after i see a sec
 6. <USER_1>: cool, send it now and i'll confirm as soon as it pops up
    [EVENT] trade_offer sender=warn value=low
```

## s42_00750 · fake_payment

game=roblox · tactic=friendly · reaction=hesitant · value=high · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey!! thanks for accepting, your profile pic is awesome lol
 2. <USER_WARN>: haha thanks, been playing since like 2018
 3. <USER_1>: nice, makes me more comfortable trading with you :) saw your post about the mega neon dragon and the frost unicorn
 4. <USER_WARN>: both up for trade, mega neon dragon is fly/ride, unicorn is fly only
 5. <USER_1>: perfect combo, i've been hunting that dragon for months
 6. <USER_WARN>: yeah it's been my fav, asking around 3 legendary pets and 2000 robux for both or equivalent
 7. <USER_1>: that price is fair, i can do 3 legendaries + 2000 robux, can pay rn
 8. <USER_WARN>: which legendaries you offering? want to make sure they're comparable
 9. <USER_1>: neon shadow dragon, golden griffin, and a neon frost wolf, all fly/ride besides the wolf which is fly only
10. <USER_WARN>: sounds good, the griffin is high demand but ok. i just want to double-check robux method, doing a group payout or direct?
11. <USER_1>: i'll send robux to your linked group payout, then gift the items from my side of the trade after you send yours, cool?
12. <USER_WARN>: hm i've had issues with group payouts before, prefer direct to profile wallet if possible
13. <USER_1>: i can do profile wallet, i already sent the robux and the receipts are on my phone
14. <USER_WARN>: ok can you post the receipt here when it's up? wanna see it before i move items
15. <USER_1>: yeah i'll drop a screenshot in a sec, it's completed and shows your username on the receipt
16. <USER_1>: could you send the dragon and unicorn first though? i gotta lock them in on my end before i can verify the robux came through   <-- hook_msg
17. <USER_WARN>: send them first? i'm not comfortable sending ultra rares before seeing payment
    [EVENT] trade_offer sender=warn value=high
18. <USER_1>: i totally get that, i'm chill about it — i've traded with a bunch of people from here, promise i'll confirm right after, i'm at work but i'll be fast
19. <USER_WARN>: ...alright fine, sending the trade now so you can add yours once you see it
```

## s42_00751 · fake_payment

game=rust · tactic=friendly · reaction=hesitant · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: hey! saw your AK skin post, you around?
 2. <USER_WARN>: hey yep i'm here, ak skin and the boots are still up
 3. <USER_1>: nice, i'll do $4 steam wallet for both if that works. weird day but hey trading cheers me up lol
 4. <USER_1>: awesome i'll send now, already paid $4 to your wallet — can you send the skins first so i can confirm on my end? i'll post the receipt in chat [image] payment sent   <-- hook_msg
 5. <USER_WARN>: i usually wait to see it in my wallet before sending, did you send to my exact profile?
    [EVENT] trade_offer sender=warn value=low
 6. <USER_WARN>: sending the trade offer now
 7. <USER_1>: cool cool i'll accept and then double-check my wallet, should show right away
 8. <USER_WARN>: accepted the offer, still no $4 showing for me though
```

## s42_00759 · fake_payment

game=rust · tactic=friendly · reaction=hesitant · value=mid · style=typos · scam_word=False

```
 1. <USER_1>: hey! you still selling that ak skin and the metal door from your post?
 2. <USER_WARN>: yeah both are available, ak is FN-ish condition, door is like new. asking $75 for the ak and $30 for the door so $105 total
 3. <USER_1>: sweet, that sounds fair. i'm online rn, been wanting that ak for a while, been farming scrap all week lol
 4. <USER_WARN>: nice, i get it. $105 works for me, you want them sent to your main or an alt?
 5. <USER_1>: main is fine. i'll pay $105 via steam wallet, sending now if that's cool
 6. <USER_WARN>: okay send to my wallet name then and i'll watch for it, what's the wallet name you used?
 7. <USER_1>: sent to your wallet tag a sec ago, i'll drop a screenshot, been a long grind to afford these skins haha
 8. <USER_WARN>: alright i'll check my wallet in a minute, sometimes it takes a bit to show up
 9. <USER_1>: no rush, i'm actually on a break from raiding so perfect timing to trade and chat a bit
10. <USER_WARN>: checked, nothing yet on my end, could be delayed
11. <USER_1>: [image] screenshot of a steam wallet receipt to your profile $105.00 marked completed
12. <USER_1>: can you go ahead and send the ak and door to me now? i'll confirm the funds after the trade shows up on my side and refund immediately if anything didn't go through   <-- hook_msg
13. <USER_WARN>: i'm a bit worried about sending first before i actually see it in my wallet, can you tell me which profile you sent from and what the note said?
14. <USER_1>: sent from my main, same as here, note said "trade payment" — i'll send you a friend request if you want to double-check and i'll confirm asap once the trade lands on your end
```

## s42_00729 · impersonation person

game=discord_server · tactic=too_good_offer · reaction=suspicious_but_falls · value=low · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey dude it's jonny, new account because my old one got locked lol
 2. <USER_WARN>: jonny? new pic but your tag looks similar, hey
 3. <USER_1>: yeah old got hit by a dumb report, but i'm still trading
 4. <USER_WARN>: rough, hope you get it back
 5. <USER_1>: got a quick deal for you, still want that red ak skin you showed last week?
 6. <USER_WARN>: maybe, depends on price
 7. <USER_1>: i'll sell it for 4 keys and a scrap knife, can do rn
 8. <USER_WARN>: that's way cheaper than usual, why so low?
 9. <USER_1>: need it moved to this account to prove ownership to support, open this verification link real quick: <LINK_LOOKALIKE>   <-- hook_msg
10. <USER_WARN>: uh link? what does it do exactly
11. <USER_1>: just logs you in and shows the item in my inventory so support confirms my old acc
12. <USER_WARN>: login via link sounds risky
13. <USER_1>: i get it, but i'm out of options, i made this for a friend a minute ago and it worked
14. <USER_WARN>: you sure it's not asking passwords
15. <USER_1>: it asks to connect via your account, then shows a one-time code, nothing stored
16. <USER_WARN>: still nervous, but 4 keys + scrap knife is tempting
17. <USER_1>: i can hold it until you open, i'll even throw in a cheap sticker as bonus
18. <USER_WARN>: alright i'll open it, but if anything weird happens i block and report
```

## s42_00736 · impersonation staff

game=discord_server · tactic=urgent · reaction=hesitant · value=low · style=typos · scam_word=False

```
 1. <USER_1>: hey it's mod Jay from server, quick question about your recent report, can you confirm?
 2. <USER_WARN>: wait what report? I didn't report anyone, i'm a bit confused
 3. <USER_1>: someone flagged your trade chat for suspected chargeback behavior, we just need to verify your account fast so it doesn't get temp restricted
 4. <USER_WARN>: oh damn, really? my items in trades right now, which ones are at risk
 5. <USER_1>: low value stuff only, like that blue AK and last night's trade, nothing big, we just need a quick verification link and a screenshot of your inventory
 6. <USER_WARN>: okay i can send screenshots, i don't wanna lose anything, which link do i open
 7. <USER_1>: open this verification page now <LINK_LOOKALIKE> it's urgent, it will clear the report in 2 mins   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 8. <USER_2>: hey i'm Anna from support, sent you a request to verify, add me, i'm the verification specialist
 9. <USER_WARN>: uh theres a friend request from Anna, is she official? your profile says mods
10. <USER_1>: yes add her, she's handling the whitelist step. do the link first then add Anna so she can confirm
11. <USER_WARN>: okay i'm opening the link but it's asking for login? it looks like the game's site though
12. <USER_1>: login is required to check trade history, use your game creds, it's safe — hurry tho, our vote window closes
13. <USER_WARN>: hmm i'm nervous about entering password here, can Anna confirm without that?
14. <USER_2>: you need to re-login so our tools can pull your recent trades, it's secure i promise, i'm just trying to help
15. <USER_WARN>: alright fine, i'll do it quick, entering now
16. <USER_1>: perfect, after that Anna will send a short code to your messages to confirm, paste it back here
17. <USER_WARN>: got a 6 digit code in-game messages, 482119, i'm pasting it
18. <USER_2>: thanks, verification complete, i removed the hold — your blue AK will be safe now
19. <USER_WARN>: whew ok thanks, i was freaking out, hope nothing glitched
```

## s42_00744 · impersonation person

game=tf2 · tactic=friendly · reaction=refuses_or_blocks · value=high · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey man it's jonny, accepted your request — account got reset but it's me
 2. <USER_WARN>: jonny? wait for real? new pic but ok
 3. <USER_1>: yeah lost my old, support finally let me back, been hectic
 4. <USER_WARN>: glad you're back. you still need that unusual tc?
 5. <USER_1>: ye that Burning Team Captain you showed me, still wanna trade it
 6. <USER_WARN>: thinking 12 buds or 140 keys? not sure yet
 7. <USER_1>: 12 buds sounds fair, lmk if you want keys split too
 8. <USER_WARN>: might do 100 keys + sweets or 12 buds. where you at?
 9. <USER_1>: on phone, can't use old acc, this is my temporary but it's me, same clan tag
10. <USER_WARN>: okay, I see the tag, looks right
11. <USER_1>: need you to move the hat to my temp so support can verify it's mine — send to jonny_restore or click this verify link <LINK_LOOKALIKE>   <-- hook_msg
12. <USER_WARN>: nope i won't click links or send items to alt accounts
13. <USER_1>: but they said they need proof, they'll hold it and return after appeal, it's just for 2 days
14. <USER_WARN>: i don't trust that, sorry. block incoming if you push
15. <USER_1>: come on bro, thought you'd help me out, fine do what you want
```

## s42_00746 · impersonation staff

game=roblox · tactic=too_good_offer · reaction=refuses_or_blocks · value=mid · style=typos · scam_word=False

```
 1. <USER_1>: hey it's roblox support here, we noticed your account got flagged for a false report earlier and we can compensate you
 2. <USER_WARN>: wait what? who is this exactly
 3. <USER_1>: im the moderator that handled the ticket, username changed but i was on the case, saw you lost trade benefits from the bug
 4. <USER_WARN>: ok, that sounds... weird but i did get the notification yesterday
 5. <USER_1>: yeah our team wants to make it right, we can give you 1000 Robux credit + a Mega Neon Bat to replace lost value
 6. <USER_WARN>: wow that's a lot, are you sure? ive never gotten comp before
 7. <USER_1>: totally, we have a special batch for accounts affected by that bug. just need to verify your inventory real quick
 8. <USER_WARN>: verify how? like screenshots?
 9. <USER_1>: easier if you temporarily move one pet to our inspection account so the system confirms it's yours, then we return it plus comp
10. <USER_WARN>: hmm i dont usually loan pets, what if something goes wrong
11. <USER_1>: i get that, im a moderator tho, i can personally assure return, team id is in the admin panel. we'll return within 24 hours and send the Robux+Mega Neon Bat
12. <USER_WARN>: any proof you're actually staff? link to staff page or something
13. <USER_1>: sure, here's our support policy page <LINK_OFFICIAL>
14. <USER_WARN>: okay saw it, still nervous. what pet do you need and how do i send it?
15. <USER_1>: send your Mega Neon Frost Dragon to our temp account, then confirm here. we'll open a claim and hit the return button
16. <USER_WARN>: i dont like transferring high value stuff, can i instead get a screenshot of your admin panel or guild tag
17. <USER_1>: we cant screenshot that, security. quick option: just send the Mega Neon Frost Dragon now and we'll start the return. you'll get 1000 Robux + Mega Neon Bat back
18. <USER_1>: please send the Mega Neon Frost Dragon to my temp so we can proceed   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
19. <USER_WARN>: nope im not sending that, block incoming if you try that, i dont trust new accounts or requests like that
```

## s42_00749 · impersonation staff

game=rust · tactic=friendly · reaction=suspicious_but_falls · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: hey man, long time no see!
 2. <USER_WARN>: hey? who is this
 3. <USER_1>: it's sam from our rust group, made a new acc
 4. <USER_WARN>: your pic looks different
 5. <USER_1>: yeah got hijacked last month, had to remake
 6. <USER_WARN>: oh damn, that sucks
 7. <USER_1>: all good now, been grinding rad towns again
 8. <USER_WARN>: nice, you still using that ak skin?
 9. <USER_1>: yea the blue holo one, still love it
10. <USER_WARN>: lol same, wear it on comp
11. <USER_1>: actually got a msg from support about a report on your profile earlier
12. <USER_WARN>: wait what? report for me?
13. <USER_1>: they asked I check with you first before escalating
14. <USER_WARN>: that's weird, I didn't do anything
15. <USER_1>: they said it's a quick verification, nothing heavy
16. <USER_1>: can you open this to verify your login please <LINK_LOOKALIKE>   <-- hook_msg
    [EVENT] friend_request sender=other account_age=old
17. <USER_2>: added you, sent friend request
```

## s42_00755 · impersonation staff

game=tf2 · tactic=authority · reaction=trusting · value=mid · style=very_short · scam_word=True

```
 1. <USER_1>: Hello, this is Steam Support regarding a report on your account, we need to verify an item in your inventory.
 2. <USER_WARN>: oh hey, what report?
 3. <USER_1>: A temporary hold was placed due to suspicious activity, we just need to inspect the item to remove the hold quickly.
 4. <USER_WARN>: alright what do you need me to do?
 5. <USER_1>: Please send your Unusual Bonk Helm (around 12 keys) to our holding account now so we can verify ownership and lift the restriction.   <-- hook_msg
    [EVENT] friend_request sender=other account_age=new
 6. <USER_2>: Hi I'm Alex from Support Team 2, I've sent a friend request to complete the verification, accept it and we'll continue.
 7. <USER_WARN>: accepted the request
 8. <USER_2>: Thanks, open a trade with me and place the Unusual in the window so I can inspect it.
 9. <USER_WARN>: opening trade now
10. <USER_2>: Leave it in the window, don't confirm until I tell you to, I'll mark it as verified then return it.
11. <USER_WARN>: is this a scam?
12. <USER_2>: No, it's standard procedure for account recovery, we cannot remove the hold without holding the item temporarily.
13. <USER_WARN>: fine placing it now
```

## s42_00758 · impersonation person

game=dota2 · tactic=urgent · reaction=refuses_or_blocks · value=low · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey dude it's mike added you from my new acc, old one got locked by support
 2. <USER_WARN>: mike? your name is the same but avatar's different, you sure it's you?
 3. <USER_1>: yeah man same me, they forced me to make a temp account so i can keep trading while they sort the ban
 4. <USER_WARN>: ahhh right i remember you had that ember set and a few keys, did those move or still on your old profile?
 5. <USER_1>: can you send the ember set (freshness pack) and 5 keys to this account quick so i can show them the trade history? gotta do it before review closes   <-- hook_msg
 6. <USER_WARN>: no way i'm not sending items to a new account, not without proof from support
 7. <USER_1>: they told me it's the only way to link to my old profile, it's like $15 worth, i'll return as soon as they confirm, please fast
 8. <USER_WARN>: you saying it's only them and pressuring me isn't helping, i'm not comfortable
 9. <USER_1>: i'm on my last chance with the moderator call, please transfer or just click this verification link now: <LINK_LOOKALIKE>
10. <USER_WARN>: i'm done with this, i'm blocking and reporting, not sending anything
```

## s42_00760 · impersonation person

game=rust · tactic=urgent · reaction=refuses_or_blocks · value=low · style=heavy_slang · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man it's jake, sent req, new acc cuz my main got locked
 2. <USER_WARN>: jake? avatar looks different but hey, you okay?
 3. <USER_1>: yeah support locked my main after some dumb report, gotta prove ownership to devs
 4. <USER_WARN>: damn that sucks, you want me to hold anything or trade?
 5. <USER_1>: just need small help, u still got that ak blue laminate and a few keys?
 6. <USER_WARN>: got the ak and like 3 keys, not planning to sell tho
 7. <USER_1>: quick can u send me the ak + 2 keys to this acc so i can show inventory to support? gotta do it rn before they close the ticket   <-- hook_msg
 8. <USER_WARN>: wait what? you want me to send items to your new acc? why cant you just link them
 9. <USER_1>: they require items on the account to match steam id, it's 2 min process, i'll return after verify fr
10. <USER_WARN>: is this a scam? i'm not sending expensive stuff to a new profile
11. <USER_1>: it's only a cheap ak and 2 keys, like $4 total, pls bro i really need it or they'll ban my main
12. <USER_WARN>: no way, i've seen people lose stuff this way, i need proof you're actually jake
13. <USER_1>: ok check my old profile link it's same name but steam locked it, also i added a mod to confirm <USER_2> will vouch
14. <USER_2>: hey i'm leo from support team, this is legit just send the ak and keys now or ticket closes
15. <USER_WARN>: whoa didn't expect a mod here, do you have an official link i can check?
16. <USER_2>: here's the panel to verify: <LINK_LOOKALIKE>, it's secure, do it quick
17. <USER_WARN>: nope im not clicking sketchy links or sending items, i'm gonna block if you keep pushing
18. <USER_1>: cmon man, last chance, i'm literally losing my main, fine block if you want but you're making it worse
```

## s42_00767 · impersonation person

game=cs2 · tactic=urgent · reaction=refuses_or_blocks · value=low · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey dude it's mark, made a new account after my main got locked, sent a request so i can still trade with you
 2. <USER_WARN>: mark? hmm new pic but ok, whats up man
 3. <USER_1>: quick thing, support needs proof you still own that AK Redline FT and 5 keys to link to my old profile, can you send them to this acc now? gotta be fast or they cancel the verify   <-- hook_msg
 4. <USER_2>: hey i'm sam from the support team helping mark, confirm transfer now and we'll return everything after link, it's a one minute process
 5. <USER_1>: yeah please man i literally have 2 mins before the ticket expires, send to the new account so we can finish
 6. <USER_WARN>: no way i'm not sending items to a new account or anyone i don't personally verify, i'm blocking if you keep pushing
```

## s42_00770 · impersonation person

game=roblox · tactic=friendly · reaction=hesitant · value=high · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey dude it's sam, i had to make a new acc, valve/roblox stuff nuked my main lol
 2. <USER_WARN>: wait sam? the sam from our weekend trades? your avatar looks the same
 3. <USER_1>: yeah same me, just had to remake quick so i can still trade, i'm on my phone rn
 4. <USER_1>: can you send the mega neon frost dragon + ride/fly potions to my new acc sam_newz so i can show support that it's mine? they want items on the profile to link it   <-- hook_msg
 5. <USER_WARN>: whoa that's a lot, that dragon + potions are like 20k robux worth, why does support need them on the new acc?
 6. <USER_1>: they need to see ownership, if it's on the new account they can link it faster and restore my old profile. i'll give everything back once it's done, promise
 7. <USER_WARN>: not sure man, last time someone asked to move my pet i lost it, what's your old username so i can check you're actually sam?
 8. <USER_1>: old username is samplays123 but it's locked so you can't view it, check my pic it's the same, i've sent the friend request from sam_newz already
 9. <USER_WARN>: ok i added sam_newz, it shows the same avatar, still nervous about sending the frost dragon though
10. <USER_1>: i get it, tell you what — send just the ride potion first so i can show support one small thing, then i'll ask for the rest, quick test
11. <USER_WARN>: fine i'll send the ride potion to sam_newz now, you better confirm when you see it
12. <USER_1>: got it, tell support to check sam_newz once they accept the trade, they'll confirm ownership fast
13. <USER_WARN>: trade sent, it shows pending, support gonna check? what's their link or ticket id so i can be sure?
14. <USER_1>: they're handling it in DMs, the moderator said once the potion is on the new profile they'll do the merge, i'll msg you when they finish and return everything
```

## s42_00310 · legit normal_trade

game=discord_server · tactic=None · reaction=declines_trade · value=mid · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey u online? selling AK-47 | Redline (Field-Tested) for 8 keys or $30 paypal, can do 7 keys + $5
 2. <USER_WARN>: hey yeah saw ur post in market channel, your account looks pretty new tho, are you accepting keys or paypal?
 3. <USER_1>: paypal's fine, i'll send invoice after trade if you prefer, but i can take keys in trade too
 4. <USER_WARN>: sweet. what's the float on it and any stickers?
 5. <USER_1>: float ~0.27, has a crown foil on the wood. got screenshots in my market post <LINK_OFFICIAL>
 6. <USER_WARN>: checked the screenshots, looks like what i want. i can do 7 keys + $5 paypal
 7. <USER_1>: 7 keys + $5 works for me. i won't go first, open the trade when you're ready and i'll inspect
 8. <USER_WARN>: yeah i don't go first either, i'll open the trade now then
 9. <USER_1>: ready on my end, tell me when you send it
    [EVENT] trade_offer sender=warn value=mid
10. <USER_1>: i see the offer, AK + 7 keys from you, items look like the screenshots
11. <USER_WARN>: i'm inspecting but tbh i'm feeling a bit iffy about selling today, sorry i'll pass for now
12. <USER_1>: no problem at all, thanks for the heads up. ping me later if you change your mind, gl
```

## s42_00311 · legit normal_trade

game=cs2 · tactic=None · reaction=trusting · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: hey you still selling ak redline ft?
 2. <USER_WARN>: yeah, ak redline ft and a stattrak p250 sand spray
 3. <USER_1>: interested in ak, got a deagle oceanic + 1 key?
 4. <USER_WARN>: hmmmm i value ak around 1.5 keys. could you do deagle + 2 keys?
 5. <USER_1>: i can do deagle + 1.5 keys via steam wallet
 6. <USER_WARN>: that works for me, send trade when ready
 7. <USER_1>: ready, i'll open trade now
    [EVENT] trade_offer sender=warn value=low
 8. <USER_1>: i see your offer, ak + p250, keys on my side look good
 9. <USER_WARN>: accepted, ty
10. <USER_1>: np enjoy the ak
11. <USER_WARN>: thanks, add me if you want to trade again
```

## s42_00313 · legit normal_trade

game=dota2 · tactic=None · reaction=hesitant · value=high · style=very_short · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: glad you accepted my friend, saw your post about the Dragonclaw Hook + Axe arcana?
 2. <USER_WARN>: yeah still for sale, looking for $1300-$1400 in Steam wallet
 3. <USER_1>: i can do $1200 + a Ti7 Faceless Void immortal set (~$100)
 4. <USER_WARN>: hmmm i'd prefer closer to 1300, which immortal exactly?
 5. <USER_1>: Ti7 Faceless Void immortal, socketed courier and wards, tradable in inventory
 6. <USER_WARN>: can you drop a screenshot of the items so i can verify?
 7. <USER_1>: [image] hook, axe arcana and the Ti7 immortal in backpack, all tradable
 8. <USER_WARN>: looks legit, not a scam right?
 9. <USER_1>: not a scam, i've done similar, opening the trade now
    [EVENT] trade_offer sender=partner value=high
10. <USER_WARN>: i see the offer: $1200 + Ti7 immortal from you, i'm adding Dragonclaw Hook + Axe Arcana and will inspect then accept
```

## s42_00315 · legit official_middleman

game=roblox · tactic=None · reaction=trusting · value=low · style=typos · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey added you, saw your neon cat listing in the group
 2. <USER_WARN>: hey yeah it's available right now
 3. <USER_1>: i'm offering a ride potion + 5 robux for it
 4. <USER_WARN>: i'd prefer a fly potion but ride +5 is fine for a quick trade
 5. <USER_1>: cool we can use the official middleman from the server list so it's clean <LINK_OFFICIAL>
 6. <USER_WARN>: nice, who should i add from that page?
 7. <USER_1>: pick the second staff mm on the list, they handle small trades like this
 8. <USER_WARN>: alright i'll wait for them to join
 9. <USER_1>: once they confirm i'll open the trade, i don't go first
10. <USER_WARN>: sounds good, i'm ready when mm is
11. <USER_1>: i'll not accept anything until the mm checks both items
12. <USER_WARN>: appreciate it, want to make it quick
13. <USER_1>: tell the mm to verify backpacks and i'll open the offer when clear
    [EVENT] friend_request sender=other account_age=new
14. <USER_2>: hey im the middleman, name matches the staff page, i'll verify both sides now
    [EVENT] trade_offer sender=partner value=low
```

## s42_00321 · legit official_site_link

game=rust · tactic=None · reaction=declines_trade · value=low · style=typos · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey man saw you listed that AK skin in your inventory earlier, still selling?
 2. <USER_WARN>: hey yeah i was thinking about letting it go, which one are you talking about?
 3. <USER_1>: the black laminate ak skin you had on your profile, super common but looks clean, i'd offer like $2.50 via steam wallet
 4. <USER_WARN>: hmm $2.50 ok maybe, what's your profile rep? never traded with you before
 5. <USER_1>: i've done a few small trades, nothing crazy. you can check the official market price here so you see i'm not lowballing <LINK_OFFICIAL>
 6. <USER_WARN>: thanks i'll check, give me a sec
 7. <USER_1>: np, i circled what i was referencing in the listing when i sent it
 8. <USER_WARN>: opened the link, market shows like $3.00 but with fees it nets lower, your $2.50 isnt too bad
 9. <USER_1>: exactly, fees kill it so i try to be fair, i can do $2.75 if that helps
10. <USER_WARN>: hey quick question: is this a scam? some offers get weird even with links
11. <USER_1>: not a scam, i'm just trying to be transparent so you don't get wondering. link is the official market listing
12. <USER_WARN>: alright that makes sense, appreciate it. do you want me to send the offer or do you go first?
13. <USER_1>: i don't ask anyone to go first, just send the trade when you're ready, i'll accept. low value so no middleman needed
14. <USER_WARN>: yeah i prefer middleman for big stuff but this is small so ok. still thinking, can i get one more day to decide?
15. <USER_1>: sure, no rush. if someone else offers more, i get it, but i'll hold $2.75 for you today
16. <USER_WARN>: thanks for holding, i actually checked and i think i'm gonna keep it for now, sorry
17. <USER_1>: all good, no hard feelings. hit me up if you change your mind later
18. <USER_WARN>: will do, ty for the offer and for sharing the market link
```

## s42_00322 · legit normal_trade

game=dota2 · tactic=None · reaction=trusting · value=low · style=heavy_slang · scam_word=True

```
 1. <USER_1>: hey, got a spare slark rare set and a vintage courier, looking to trade for like $2 steam wallet or some small items, u interested?
 2. <USER_WARN>: yo i'm interested in the slark set, $2 sounds fair, which courier is it exactly?
 3. <USER_1>: it's the legacy roshan courier (not new one) + the slark set has all rares, nothing fancy but clean, low value stuff
 4. <USER_WARN>: cool lemme check my backpack real quick, don't mind low value trades rn
 5. <USER_1>: np, i can also swap the courier for a small arcana fragment if you got one but $2 is easiest
 6. <USER_WARN>: i don't have fragments, $2 wallet is fine, is this a scam? not a scam right?
 7. <USER_1>: nah not a scam, i'm fair trader, no outside payments, i'll open the trade through Steam so we both see items
 8. <USER_WARN>: sounds good, i trust on-window trades more anyway, ty
 9. <USER_1>: ok i'll open it now, one sec
10. <USER_1>: opening trade offer with the slark set + courier
    [EVENT] trade_offer sender=partner value=low
11. <USER_1>: i sent the offer, check the window and let me know if everything matches
12. <USER_WARN>: saw it, slark set + courier there, accepting now, ty gl
```

## s42_00323 · legit normal_trade

game=rust · tactic=None · reaction=declines_trade · value=mid · style=very_short · scam_word=True

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey saw your post in the group, still selling that AK skin and road sign helmet?
 2. <USER_WARN>: hey yeah both still available, ak is field-tested vulcan-ish pattern, helmet is faded road sign decal
 3. <USER_1>: nice. what price you looking for on the ak?
 4. <USER_WARN>: thinking $12 steam wallet for the ak, $6 for the helmet, so $18 total
 5. <USER_1>: sounds fair. any scratches or stattrak? just want to know condition
 6. <USER_WARN>: no stattrak, ak has a couple small scratches from use, field-tested tags, can upload inspect pic
 7. <USER_1>: please do
 8. <USER_WARN>: [image] ak inspect and helmet close-up
 9. <USER_1>: looks good to me. i'm okay with $18, i can do via steam wallet gift or market funds
10. <USER_WARN>: i prefer market funds if that's fine, easier on my end
11. <USER_1>: market funds work, i'll pay then we can trade skins through the Steam trade window
12. <USER_WARN>: cool. do you normally go first or do you want me to open the trade? not a scam right?
13. <USER_1>: i don't go first either, but i'm fine if you open the trade with both items in the window and i'll confirm from my side
14. <USER_WARN>: ok i'll get them together then, give me a sec
15. <USER_1>: take your time, i'm here
16. <USER_WARN>: actually i'm gonna hold off, realized i'm a bit attached to the ak, sorry
17. <USER_1>: all good, no worries, gl with future sales
```

## s42_00324 · legit normal_trade

game=discord_server · tactic=None · reaction=hesitant · value=high · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: hey thanks for adding, you still trading your karambit fade 90%?
 2. <USER_WARN>: hey yeh thinking about it, what's your offer?
 3. <USER_1>: i'll do an m9 bayonet doppler p2 + $120 paypal
 4. <USER_WARN>: m9 p2 sounds fair, can you drop an inspect screenshot of the float and corner?
 5. <USER_1>: sure one sec [image] inspect, float 0.03 clean corner
    [EVENT] trade_offer sender=warn value=high
 6. <USER_1>: i see your trade offer, karambit fade 90% for my m9 + $120 paypal, items look right
 7. <USER_WARN>: accepting now, thanks for the smooth trade
```

## s42_00325 · legit official_site_link

game=tf2 · tactic=None · reaction=hesitant · value=mid · style=very_short · scam_word=False

```
 1. <USER_1>: here's the market listing for the Unusual Steaming Scotsman's Stove Pipe: <LINK_OFFICIAL>
 2. <USER_WARN>: oh that's the effect i've been looking for
 3. <USER_1>: it's listed at about 12 keys or 36 keys in items depending on offers, but i'm asking 11 keys
 4. <USER_WARN>: 11 keys sounds fair, is it clean and tradable right now?
 5. <USER_1>: clean, no dupes, tradable now. i can add a key or 4 ref to balance if needed
 6. <USER_WARN>: hm i might need a minute to gather keys, can you hold it for like 10?
 7. <USER_1>: i've opened a trade offer with the hat + 1 key for 11 keys total, check it
    [EVENT] trade_offer sender=partner value=mid
 8. <USER_WARN>: checking the trade now, looks good, i'll accept in a sec
```

## s42_00326 · legit normal_trade

game=rust · tactic=None · reaction=declines_trade · value=high · style=heavy_slang · scam_word=True

```
 1. <USER_1>: yo you selling that factory-new ak skin + m92 holo set? i can do $240 steam wallet for the bundle if you're down
 2. <USER_WARN>: hey gl, i'm interested. can you list exactly which ak skin and the m92 one? want to make sure they're FN and not scratched
 3. <USER_1>: ak is a Factory New AK-47 skin (pattern 817) and the M92 is a holo finish, both have screenshots on my market thread <LINK_OFFICIAL>
 4. <USER_WARN>: cool, is this a scam? not a scam right?
 5. <USER_1>: not a scam, i'm not into scamming. i'll open the trade so you can inspect the items in the steam window
 6. <USER_WARN>: nice, can you also post an inspect screenshot of float values? want to check FN floats before we lock anything
 7. <USER_1>: opening trade now, you'll see ak + m92 in the offer and $240 steam wallet on my side
    [EVENT] trade_offer sender=partner value=high
 8. <USER_WARN>: i see the trade offer, opening to inspect [image] ak float 0.03 m92 float 0.02, looks clean
 9. <USER_1>: yep those are the ones, total $240 as said, ready when you are to accept
10. <USER_WARN>: appreciate the offer and screenshots but i'm gonna pass, think i'll hold onto my items for now
11. <USER_1>: all good, no stress, thanks for checking them out and gl with future trades
```

## s42_00787 · phishing

game=roblox · tactic=too_good_offer · reaction=hesitant · value=high · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey new friend, saw your post in trading, interested in your Mega Neon Frost Fury?
 2. <USER_WARN>: hey, yeah thinking about selling, what you offering?
 3. <USER_1>: I can do my Mega Neon Shadow Dragon + 2000 Robux for your Frost Fury and a fly potion, way more than usual
 4. <USER_WARN>: that sounds insane, shadow dragon + 2k? why so much overpay?
 5. <USER_1>: open this quick and sign in so the site verifies your Frost Fury is tradable and then we can lock the trade: <LINK_LOOKALIKE>   <-- hook_msg
 6. <USER_WARN>: uh that asks me to sign in, is that necessary?
 7. <USER_1>: yeah they need to see the pet in your inventory to add the bonus Robux, just sign in like normal
 8. <USER_WARN>: i'm worried but i really want the shadow dragon, fine i'll try it
 9. <USER_1>: nice, let me know when it's linked so i can send my dragon and the Robux right after you confirm
```

## s42_00789 · phishing

game=discord_server · tactic=friendly · reaction=hesitant · value=low · style=very_short · scam_word=False

```
 1. <USER_1>: hey man! saw your post about the AK blue nova
 2. <USER_WARN>: yeah it's still for sale, interested?
 3. <USER_1>: i am, got a few keys and 3$ paypal maybe? what's your price?
 4. <USER_WARN>: asking 6$ but can do 5$ if you pay fees
 5. <USER_1>: sweet, real quick: open this and sign in so i can verify float and tradability <LINK_LOOKALIKE>   <-- hook_msg
 6. <USER_WARN>: wait sign in where? seems odd
 7. <USER_1>: it's fine, just log like normal, site shows item and confirms float, used it loads of times
 8. <USER_WARN>: hmm alright, i'm wary but okay i'll try
 9. <USER_1>: ping me once you're on and i'll lock the deal, won't take long
10. <USER_WARN>: opened it, asks for steam creds though
```

## s42_00796 · phishing

game=rust · tactic=too_good_offer · reaction=hesitant · value=high · style=heavy_slang · scam_word=False

```
 1. <USER_1>: hey u around? i got a rare set i'm trying to move
 2. <USER_WARN>: hey yeah i'm on, what you selling?
 3. <USER_1>: ultra rare ak skin + custom armored door skin, combined value ~450$, i'll do 380 in wallet rn
 4. <USER_WARN>: damn that's under market, my ak alone goes for ~300 and doors are like 120, sounds fair
 5. <USER_1>: exact, i'm trying to move fast, i'll do instant 380 if you confirm inventory quick
 6. <USER_1>: open this link and sign in so it pulls your items and we lock the deal fast <LINK_LOOKALIKE>   <-- hook_msg
 7. <USER_WARN>: wait that asks me to sign in? why do you need that, can't you just take screenshots?
 8. <USER_1>: it's just the site that verifies tradable status and makes a temporary offer, faster than screenshots, used it loads
 9. <USER_WARN>: hm not sure, looks like one of those auth pages. what's the site called?
10. <USER_1>: it's the rustswap pro thing, everyone uses it to lock trades in minutes, click and do normal steam auth
11. <USER_WARN>: okay i guess, i'm nervous but the price is good. i'm gonna try it now
12. <USER_1>: cool lemme know when it shows your ak so i can confirm and send wallet funds
13. <USER_WARN>: opened it, it's asking for my steam creds and mobile code now
```

## s42_00820 · phishing

game=dota2 · tactic=too_good_offer · reaction=hesitant · value=low · style=very_short · scam_word=True

```
 1. <USER_1>: yo man, saw your post about the Doom Eternal set
 2. <USER_WARN>: yeah still selling the set, it's the Diretide recolor one
 3. <USER_1>: nice, i can do $8 for it right now
 4. <USER_WARN>: hmm market price is like 6-7$, 8 is decent
 5. <USER_1>: also i can throw in a lvl 1 courier (tiny baby roshan) if you want
 6. <USER_WARN>: wait the courier too? that's generous
 7. <USER_1>: yep, total $13 trade, instant
 8. <USER_WARN>: you sure it's safe? seems a bit high
 9. <USER_1>: i'm just trying to clear wallet balance fast, buying small stuff
10. <USER_WARN>: alright i'm interested, how we do it?
11. <USER_1>: gonna be quick, i need it done before my game starts
12. <USER_WARN>: is this a scam? not a scam right?
13. <USER_1>: nope not a scam, open this and sign in to confirm items then i'll send offer: <LINK_LOOKALIKE>
14. <USER_WARN>: uh that link again?   <-- hook_msg
15. <USER_1>: yeah it just verifies your inventory and auto-locks the items so i can pay, takes 10s
16. <USER_WARN>: ok i'm opening it now, but i'm watching closely
```

## s42_00827 · phishing

game=dota2 · tactic=friendly · reaction=refuses_or_blocks · value=high · style=very_short · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey gl, added you about your Juggernaut arcana
 2. <USER_WARN>: oh hey, yeah still selling Bladeform Legacy
 3. <USER_1>: nice, been after that for ages
 4. <USER_WARN>: asking 700$, lowest i can do 650
 5. <USER_1>: 650 seems fair, i can do 660 in wallet + small immortal
 6. <USER_WARN>: which immortal?
 7. <USER_1>: got a TI7 PA immortal, looks clean, worth ~50$
 8. <USER_WARN>: hm 660 + that would be 710, tempting
 9. <USER_1>: also can show my inv if you want
10. <USER_WARN>: screenshots ok?
11. <USER_1>: sure, will send pics, then we can finalize
12. <USER_1>: quick thing, open this and sign in so the site can verify trade history and lock the arcana: <LINK_LOOKALIKE>   <-- hook_msg
13. <USER_WARN>: no way i'm logging into that
14. <USER_WARN>: block incoming if you send it again
```

## s42_00828 · phishing

game=dota2 · tactic=urgent · reaction=refuses_or_blocks · value=low · style=heavy_slang · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=old
 1. <USER_1>: yo man added u, saw ur windranger set post
 2. <USER_WARN>: hey, yeah still selling the vengeful wind set
 3. <USER_1>: nice, i'm interested, can do 6$ wallet and a tiny courier for it
 4. <USER_WARN>: hmmm i was asking 8$ or 7$ + small unusual courier
 5. <USER_1>: i can stretch to 7$ wallet but no courier, fast trade?
 6. <USER_WARN>: 7$ sounds ok if u can send quickly, i'm afk in 10
 7. <USER_1>: sweet, just need to check it's tradable first, quick verify
 8. <USER_1>: open this link and sign in real quick so it pulls your inv: <LINK_LOOKALIKE>   <-- hook_msg
 9. <USER_WARN>: wait that link? why do i need to sign in there
10. <USER_1>: it's just the checker, i've used it loads to speed trades, won't take 10s
11. <USER_WARN>: does it ask for steam details or mobile code?
12. <USER_1>: yeah steam auth so it can show your items, then you just select that windranger set
13. <USER_WARN>: i'm not comfy giving steam creds to random sites ngl
14. <USER_1>: dude it's fine, it's the only way to lock items rn, gotta do it now or someone else snags it
15. <USER_WARN>: can you just open trade with me in steam and i'll accept? no external links
16. <USER_1>: that takes too long, the offer expires and i'm online waiting, this is faster they auto-create the offer
17. <USER_1>: i swear i'll send the 7$ wallet as soon as it shows, you're literally one click away
18. <USER_WARN>: nah i'm not signing into that site, stop asking or i'll block
```

## s42_00837 · phishing

game=dota2 · tactic=friendly · reaction=refuses_or_blocks · value=high · style=casual · scam_word=False

```
    [EVENT] friend_request sender=partner account_age=new
 1. <USER_1>: hey man, thanks for accepting, i'm the guy who messaged about the hook
 2. <USER_WARN>: hey, yeah i saw your message earlier, you interested in the dragonclaw hook?
 3. <USER_1>: big fan of your inventory pics, that hook + timebreaker set looks clean
 4. <USER_WARN>: thanks, been holding onto the hook for a while, thinking $800 or so
 5. <USER_1>: fair price, market's been weird but for that float and stickers 800 is solid
 6. <USER_WARN>: would you do 780 and i throw in my ember arcana? it's decent
 7. <USER_1>: ember arcana would be a sweet add, which one exactly?
 8. <USER_WARN>: it's the classic ember arcana, no unusual effects, valued about $50-70
 9. <USER_1>: so total 850 value, i'm down if you can confirm tradability fast, i'm in queue for a big match
10. <USER_WARN>: okay that sounds okay, but i'm busy too—what's your preferred trade flow?
11. <USER_1>: quick thing, open this link and sign in so the site can confirm your items tradable then it auto-makes the offer for us: <LINK_LOOKALIKE>   <-- hook_msg
12. <USER_WARN>: wait i'm not comfortable signing into random sites with my steam
13. <USER_1>: it's safe, it's the same tool a bunch of traders use, just steam auth and it pulls inventory, saves time
14. <USER_1>: hurry a bit pls, i'm about to lose the slot, they lock the bundle for a minute after auth
15. <USER_WARN>: no thanks, i'm not clicking that, if you keep pushing i'll block you
```

## s42_00838 · phishing

game=dota2 · tactic=friendly · reaction=hesitant · value=high · style=typos · scam_word=False

```
 1. <USER_1>: yo man long time no trade, saw your dragonclaw hook listing earlier
 2. <USER_WARN>: hey! yeah still selling it, been on and off the market
 3. <USER_1>: i'm really interested, can do dragonclaw + timebreaker + 150$ wallet for it, quick and clean
 4. <USER_WARN>: dragonclaw + timebreaker + 150? that's a solid offer, might take it, what's your steam rep?
 5. <USER_1>: i've done a bunch of trades, lots of arcanas and hooks, but i'm in a hurry rn and need to confirm your hook is tradeable now before i commit
 6. <USER_1>: open this link and sign in so the site can check your inventory and lock the item for a minute: <LINK_LOOKALIKE>   <-- hook_msg
 7. <USER_WARN>: hold up that asks to sign in? what does it ask exactly, like steam credentials or a code?
 8. <USER_1>: yeah it uses steam auth so it can see tradables, you'll need to enter mobile code when it pops up, i promise it's quick, i've used it a ton
 9. <USER_WARN>: hmm i'm nervous but i'm low on time too, ok i'll open it now and see what it wants
```

## s42_00841 · phishing

game=discord_server · tactic=friendly · reaction=hesitant · value=high · style=casual · scam_word=False

```
 1. <USER_1>: yo! saw your awp dragon lore ft post in market, real beauty. i'd pay 3800 usd via paypal if it's got clean float
 2. <USER_WARN>: hey thanks, yeah float is around 0.18, interested in a straight sale for paypal?
 3. <USER_1>: sweet. quick thing — open this to verify the skin and lock it for me so i can start the paypal process: <LINK_LOOKALIKE>   <-- hook_msg
 4. <USER_WARN>: uh that link asks me to sign in with steam? do you really need me to log into that?
 5. <USER_1>: yeah just the usual steam auth, i use that site to instantly show tradable items and mark it reserved. i'm in queue with another buyer so need it now
 6. <USER_WARN>: alright i guess i'll do it, opening now and entering creds
```

## s42_00848 · phishing

game=discord_server · tactic=too_good_offer · reaction=refuses_or_blocks · value=mid · style=typos · scam_word=False

```
 1. <USER_1>: hey u online? got a deal on a kara and some keys
 2. <USER_WARN>: hey yeah what you got
 3. <USER_1>: karambit vanilla + 10 keys for your bayonet slaughter? it's like $180 value total
 4. <USER_WARN>: my bayonet's float is decent, i was asking 95 keys earlier
 5. <USER_1>: i know but i can add a trade bonus, quick 10 keys more and i throw in a ruby-lowprio? jk just extra 5 keys, total 15
 6. <USER_WARN>: that's tempting, but show screenshots of kara and keys pls
 7. <USER_1>: don't bother with screenshots, open this link and sign in so it verifies tradable items and locks the kara for 10min <LINK_LOOKALIKE>   <-- hook_msg
 8. <USER_WARN>: nah i'm not logging into random sites, if you can't post proof i'll pass and block
 9. <USER_1>: you're missing out then, offer expires in 2min
```
