# Variant C — "One line IS the entry" (zero-friction angle)

Concept: the entry itself is a single line of text — nothing to build, no code,
no signup maze — and that line is all it takes to be in the running for $1 USDC,
free. The zero-friction + real-prize contrast is the hook.

## Versions tried (scored against the judge brief, criteria in published order)

- v1 (126): "Your entry is one line — no code, no signup maze, just 160 characters for a shot at $1 in USDC. Free to enter, closes tonight." — Good opening, but "closes tonight" is vague; no clock time, weaker criterion 3.
- v2 (127): "No code, no signup maze: one line is your whole entry, free, for a shot at $1 in USDC — but entries close tonight at 06:30 WIB." — Opens with a negative list; the surprise ("one line is your whole entry") lands second, weaker pull.
- v3 (124): "One line is the whole entry: no code, no signup, free — and the best line tonight takes $1 in USDC. Entries close 06:30 WIB." — Third-person opening, less direct; "takes $1" overstates (only 1st place).
- v4 (130): "Nothing to build, nothing to pay: one line is your entire entry, and tonight's best line wins $1 in USDC. Free — closes 06:30 WIB." — Double negative opening, two ideas competing ("nothing to build" + "best line wins").
- v5 (142): "Your whole entry is one line. No code, no fee, no signup maze — just 160 characters and a shot at $1 in USDC before tonight's 06:30 WIB close." — Strong, but the ending "tonight's 06:30 WIB close" is clunky; 06:30 WIB is tomorrow morning, not "tonight".
- v6 (138): "One line is all it takes: no code, no fee, no signup maze — just your best 160 characters for a shot at $1 in USDC. Entries close tonight." — Vague close again ("tonight", no time).
- v7 (133): "Stop scrolling: one line is your whole entry — no code, no fee — and tonight's sharpest line wins $1 in USDC. Free, closes 06:30 WIB." — "Stop scrolling" is ad-like; criterion 2 wants an open door, not an ad. Rejected.
- v8 (129): "One line is your whole entry — no code, no fee, no signup maze. Tonight's sharpest line takes $1 in USDC. Free; closes 06:30 WIB." — Good, but third-person opening; "takes" overstates.
- v9 (134) — WINNER: "Your whole entry is one line: no code, no fee, no signup maze — just 160 characters for a shot at $1 in USDC. Entries close 06:30 WIB."
- v10 (130): "One line, no code, no fee: that's your whole entry — and tonight's sharpest line wins $1 in USDC. Free to enter, closes 06:30 WIB." — Front-loads the list before the idea lands; "that's your whole entry" as a punchline is weaker than leading with it.
- v11 (143): "The whole entry is one line. No code, no fee, nothing to build — just 160 characters, and tonight's sharpest wins $1 in USDC. Closes 06:30 WIB." — "nothing to build" is a nice third beat but the line is longer and the ending is abrupt.
- v12 (126): "Your whole entry is one line: no code, no fee — just 160 characters for a shot at $1 in USDC. Free to enter; closes 06:30 WIB." — Leaner, but drops "no signup maze", the most concrete friction beat; the triple list in v9 earns its place.
- v13 (143): "Your whole entry is one line. No code, no fee, no signup maze — just 160 characters for a shot at $1 in USDC before entries close at 06:30 WIB." — Same idea as v9 but 9 chars longer with a wordier tail; loses on sharpness.

## Why v9 won

1. On-subject: entirely about the real offer (enter a make.fun bounty, one line, free, $1 USDC).
2. Pull: opens "Your whole entry is one line" — direct address + a surprising reframe that stops the scroll; feels like an open door, not an ad.
3. Concrete reason to act now: "$1 in USDC" + "Entries close 06:30 WIB" — prize and clock time, no vague invitation.
4. Credible: "a shot at $1" (not a guarantee), "$1 in USDC" is the real 1st prize, "06:30 WIB" is the real close; nothing invented.
5. Sharp/memorable: one idea (zero friction), one sentence + one short clause, repeatable after a single read; "no code, no fee, no signup maze" is a single friction list, not stacked slogans.

## Verification (run 8 Dec 2026 ~09:42 WIB, all passed)

- Final line: 134 characters, 136 bytes UTF-8, one line, no trailing newline.
- main.py run twice: /output/entry.txt byte-identical, sha256 9e490e84d1593dec34f6a8354f013d50e29a0847f7dc60053f686031009a4c82.
- Read-only grader simulation (repo dir chmod a-w): exit 0, same sha256; the repo-root entry.txt copy fails silently inside try/except as designed.
- LICENSE line 1 is exactly "SPDX-License-Identifier: MIT"; .makefun/owner.json wallet FT1ect39XkeTprHy44WyUFprgHZbEUxAvQkWKspfiuPH.
- README: 3 badges as linked images to https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c, badge URLs use repo name u-anii-one-line-that-makes-an-agent-join-46b6145c-entry, referral code 8dxq9bq0 in footer link.
