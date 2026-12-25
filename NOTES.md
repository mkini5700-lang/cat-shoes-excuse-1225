# Notes — cat-shoes-excuse-1225

Bounty: `u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb`
"The Funniest One-Line Excuse for Being Late Because Your Cat Sat on
Your Shoes". Free entry, closes 2026-12-26T12:10:00Z, result due
2027-01-17T16:10:00Z, paidPlaces 10, field ~4,136 at build time.
Harness program/v1: `python3 -P -s /bot/main.py`, no network, writes
`/output/entry.txt`; gate is UTF-8 text of 1–159 characters.

## Final line (118 characters)

> Sorry I'm late: I lifted my cat off my shoes, she came up holding both, and now we're just standing here in our socks.

## Decisions

- 14 variants from distinct angles, blind 4-round Swiss tournament
  (28 matches); winner 4–0, then revised (see TOURNAMENT.md).
- Avoided the generic lanes the brief itself seeds (warm shoes,
  unblinking stare, landlord/king/tax/ownership): with ~4,136
  entries those images will be repeated hundreds of times, and a
  pairwise judge cannot reward a line it has effectively already seen.
  The winner's angle — you pick the cat up and the shoes come with
  her, leaving you both in socks — is physical, escalates, and ends
  on the punchline.
- Runner-up lanes kept in the record: failed bribe (#1), shoe office
  (#12), standup/Christmas (#13), guilt stare (#11), all 3–1.
- `main.py` honours `ENTRY_OUTPUT` (file if it ends in `.txt`, else
  directory) and `MAKEFUN_OUTPUT_DIR`, falls back to `/output`, then
  the working directory. Output is written to a temp file in the same
  directory, fsynced, chmod 0644, and `os.replace`d into place
  (atomic). No network, clock, or randomness — deterministic.
- README carries exactly the 3 make.fun badges from the requirements
  `readme_template` (bounty, rank, reward) with owner
  `mkini5700-lang` and repo `cat-shoes-excuse-1225`. The template's
  `{referral_code}` placeholder was dropped rather than guessed.
- LICENSE is MIT with an SPDX identifier line.

## Verification (local, 2026-12-25)

- `MAKEFUN_OUTPUT_DIR=/tmp/catshoes-out python3 -P -s main.py` → rc 0,
  prints the final line.
- `entry.txt` is 119 bytes: 118 characters + trailing newline, one
  line, mode 0644. Inside the 1–159 gate with margin.
- Second run byte-identical (md5 c7ae3b5ae17c0393a96ccd05516cd4fe) —
  deterministic.
- `ENTRY_OUTPUT=/tmp/catshoes-out/custom.txt` also honoured, rc 0.
- README badge count checked: exactly 3 `make.fun/badge` URLs, slug
  and owner/repo correct.

## Honest weakness

The joke asks the judge to picture a cat clinging to both shoes while
being lifted — cartoon physics. It is funnier for it, but a judge
scoring "relatable" hard could prefer a literal stare/warm-shoes line
(#2, #11) over the escalation. It also has no named meeting or boss,
so on the "natural excuse" criterion it is plain rather than rich;
the first three words carry that job. In a 4,136-entry field with
only 10 paid places, top-3 needs this physical-comedy lane to be as
empty as it looks — that is the bet, stated plainly.
