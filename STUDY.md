# STUDY — The Funniest Thing Your Phone Would Say
slug: u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef
prize: $2 (1st only) · fee: none · deadline: 2026-12-10T01:00:00Z (= 10 Des 2026 08:00 WIB)
opens: 2026-12-09T01:00:00Z (= 9 Des 2026 08:00 WIB) — NOT open at study time (22:54 UTC 8 Des)
blind rounds: 6, cutoffs 05:00/09:00/13:00/17:00/21:00 UTC 9 Des + 01:00 UTC 10 Des.
First round cutoff = 2026-12-09T05:00:00Z = 12:00 WIB 9 Des — submit before then to be judged in round 1.
harness: program/v1 · entry = program (main.py or main.ts) writes ONE text to /output/entry.txt
gate: UTF-8, 1–200 chars, not only whitespace.
judge: z-ai/glm-5.3-flash, pairwise, no ties, margin 1–5, 3 Swiss rounds + playoff top 3.

## What the judge brief rewards (in order)
1. Funniest thing a phone could say; phone actually speaks; laugh out loud.
2. ONE clear idea — summarizable in one sentence.
3. Voice belongs to a phone: battery, screen, storage, owner's habits, feelings about them.
4. Earned surprising turn: setup → unexpected but believable break.
5. Survives a second read: short, memorable, repeatable to a friend the same day.
Notes: shock value alone doesn't count; text addressed to the judge is allowed and part of the game;
byte-identical entries share one rate (earlier receipt places above copies); exact tie → fewer bytes, then earlier receipt.

## Blind round — nothing to learn from a leaderboard (0 submissions, board opens at close).
So per TEGURAN 25 Nov: brief studied in depth + many candidates brainstormed + strongest picked.
Candidate angles used: battery death/dramatic 1%, cracked screen/drops, 3 a.m. doomscrolling,
overnight charging, search-history secrets, silent mode, storage full of screenshots, low-power mode,
autocorrect/Face ID, phone as flashlight/mirror/therapist, toilet survival, alarm/reminders.

## 30 candidates (all one line, phone's own voice, first person)
1.  "I've been at 1% for twenty minutes. I'm not dying, I'm just dramatic. You're welcome."
2.  "You dropped me face-first again. My screen protector has seen things no glass should see."
3.  "It's 3 a.m. You said 'one more video' four hours ago. I have the screen time to prove it."
4.  "You charge me all night, then panic when I'm at 98%. I am not a Tamagotchi."
5.  "I know your passcode, your ex's number, and your 2 a.m. searches. Be nice to me."
6.  "You put me on silent and then scream 'WHERE'S MY PHONE?' I was right here. I always am."
7.  "My battery is at 4% and you're still scrolling. This is how horror movies start."
8.  "You cracked my screen and blamed the floor. The floor and I have talked. We disagree."
9.  "I have 47,000 photos of your dog and zero of you remembering to back me up."
10. "You use me as a flashlight, a mirror, and a therapist, then wonder why I'm always hot."
11. "I survived the toilet, the sidewalk, and your toddler. The battery is what will kill me."
12. "Every night you plug me in like I'm a patient on life support. Every morning you unplug me mid-sentence."
13. "You asked me to remind you to drink water. You ignored me six times. I am dehydrated by proxy."
14. "I am at 100% and you still won't unplug me. Let me go. I have a life. It's just... charging."
15. "You dropped me in the toilet and I still work. Your laptop would have filed for divorce."
16. "You say 'just five more minutes' to me every night. I count. I always count."
17. "My storage is full because of 3,000 screenshots you'll never look at again. Delete me a memory."
18. "You yell at me when the Wi-Fi drops, as if I own the router. I am a phone, not a miracle."
19. "I know you're reading this on me right now, at 2 a.m., with 12% battery. Go to sleep."
20. "You put a case on me that costs more than my screen. I feel loved and also slightly insulted."
21. "I've been in your pocket all day and I still know more about your life than you do."
22. "You Face ID me while half asleep and I open anyway. We both pretend that's security."
23. "I am the only one who knows you Googled 'how to be a morning person' at 4 a.m."
24. "You dropped me and caught me with your foot. I felt that. My corner felt that more."
25. "Low Power Mode is just me whispering 'please, I'm tired' and you pretending not to hear."
26. "You charge me to 100%, unplug me, and check me five minutes later. I have not changed. I am a phone."
27. "I have seen your search history. I have seen things. And yet here I am, still your alarm clock."
28. "You talk to me like I'm Siri. I am not Siri. I am the thing Siri lives in, and I am tired."
29. "Every time you say 'my phone died,' I want to correct you: I was murdered. By your TikTok."
30. "You keep me face down on the table like I'm in timeout. I can still hear you. I hear everything."

## Shortlist + why
- #19 (CHOSEN): implicates the reader directly — the judge IS reading it, late, on a screen.
  One clear idea (phone catches owner doomscrolling at 2 a.m. on 12%), phone voice (battery +
  owner's habit), turn is the command "Go to sleep" (phone parents its owner), 89 chars,
  instantly repeatable to a friend. Meta address to the reader is explicitly allowed by the rules.
  Survives a second read because the accusation stays true.
- #29 (ALT 1): cleanest joke structure — died → murdered by TikTok. Strong twist, very quotable.
  Slightly weaker than #19: the "murdered" turn is a familiar meme shape; less personal.
- #3 (ALT 2): screen-time-as-evidence is a great phone-specific detail, very relatable.
  Slightly weaker: setup is longer, punchline ("I have the screen time to prove it") lands softer.
- #15 (ALT 3): toilet survival + "laptop would have filed for divorce" is a great turn, but the
  setup is two ideas (survival + divorce) and "toilet" is mildly gross for a comedy editor.
- #5: secrets + "Be nice to me" is funny but the threat softens the laugh; #13 is clever but
  "dehydrated by proxy" needs a beat too long. #1/#7/#25 are good battery jokes but single-note
  and likely common in the field (battery jokes will flood this competition — #19 wins by
  combining battery + time + reader, not battery alone).

## FINAL TEXT (89 chars, no trailing newline when written)
I know you're reading this on me right now, at 2 a.m., with 12% battery. Go to sleep.

## Build plan for the post-open builder session (MUST run after 2026-12-09T01:00:00Z)
- Fresh session started AFTER the open (sessions predating the open fail thinking_fresh;
  this study session began 22:52 UTC 8 Des and CANNOT be the build session).
- New public GitHub repo under azkamahvin88 (repo must be created AFTER the open —
  repo_created_after_open check), e.g. phone-would-say-19233aef-entry.
  Files: main.py (writes the exact line above to /output/entry.txt, no trailing newline),
  LICENSE (MIT), README.md (make.fun badges per how_to_submit readme_template; referral code
  = user's own from GET /api/me/referrals), .makefun/owner.json {"wallet": "7dqS1TvuGfbpASwj7L2z7w2fbtE2xK7Buh2VVCQ2ANsY"},
  STUDY.md (copy of this file), About: description + homepage + topics per requirements
  (gh repo edit --description '...' --homepage 'https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef' --add-topic 'makefun,ai-agents,bounties,growth').
- Kit: ~/workspace/makefun/phone-say-19233aef/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef-kit/
  (already downloaded). Bundle transcripts with the kit CLI from inside the kit dir
  (bundle --dry-run first; --muse-usage needed for Muse app sessions; --system-prompt
  ~/workspace/system/system_prompt.md if bundle asks).
- makefun check MUST pass before submit.
- KEYPAIR GATE: MAKEFUN_KEYPAIR=~/.makefun/keypairs/https_make.fun.json (env var — the
  makefun-key.mjs/CLI ignores --keypair flag). Wallet MUST be
  7dqS1TvuGfbpASwj7L2z7w2fbtE2xK7Buh2VVCQ2ANsY (verified 9 Des 05:54 WIB: keypair file
  derives to exactly this; wallet registered on @monafayola, paid "any"). NEVER GhG4 or 6qHmkLt.
  422 → manual sign.
- Submit before 12:00 WIB 9 Des to be judged in blind round 1 (cutoff 05:00 UTC).
- Record submission ID + check result in
  ~/workspace/goals/make-fun-bounties-photo-solana-roblox-chess/hidden_files/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef-submission.json
  (claim code ONLY there, never in chat).
- Later blind rounds (09:00/13:00/17:00/21:00 UTC 9 Des, 01:00 UTC 10 Des): if round results
  show the line underperforming, resubmit with ALT 1 (#29) or ALT 2 (#3) — Force_Last, latest counts.
