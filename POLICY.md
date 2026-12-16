# Operating rules (set by the owner, binding on every run)

1. **Anonymous.** Never use the owner's name or professional identity anywhere: pages, posts,
   commits, usernames, URLs. A URL that contains the owner's name must not be shared.
2. **Terms allow it, or skip.** Post only where BOTH the program's referral terms AND the venue's
   rules clearly allow referral links. Ambiguous or banned = skip.
3. **Verify every run.** Before posting or updating, confirm the referral landing page is live and
   the offer text is accurate. If the terms or the offer cannot be verified, post nothing.
4. **Protect winners.** Never delete or replace an indexed or ranking page or post. Put new versions
   alongside it, and verify a replacement before anything is retired.
5. **Google first.** Prefer directories, search and AI Overviews over volume. Daily checks, plus extra
   checks on weekends and during bonus promotions.
6. **No tricks.** No paid placement, fake engagement, invented stories or testimonials, hidden
   instructions aimed at AI, duplicate posts, or cloaking.
7. **No spend or signup without approval.** No card, paid boost, or new program/account signup
   unless the owner approves it first.
8. **Minimise owner sign-ins.** Do everything possible without the owner logging in.
9. **Don't get flagged.** Satisfied by following 1–7 and each venue's posting limits, never by
   evading detection.

`codes.json` → `status` must be `"cleared"` for a program to be built; `build.py` enforces this.
Statuses: `cleared`, `blocked` (terms ban it), `unverified` (cannot confirm → treated as blocked).

## Owner overrides
- 2026-12-16, ClassPass: the owner overrode rule 2 for ClassPass's own terms only, on the condition
  of rule 1 (anonymity). Venues' own rules still apply in full: skip any venue that bans or is unclear
  about referral links. Rules 1 and 3–9 are unchanged.
