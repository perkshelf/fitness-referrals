# Daily check (run by a Claude scheduled task)

Read POLICY.md first; it overrides everything below. Then, for each program in codes.json:

1. Find the program's current official referral terms (search; fetch the page if reachable).
   - If the terms forbid public, SEO or website posting of referral links, set `status` to `blocked`
     with a dated `status_reason`.
   - If you cannot read the terms, or they're ambiguous, set `status` to `unverified`.
   - Only clear, current permission → `cleared`. Never upgrade a status on guesswork.
2. For `cleared` programs only: confirm the referral landing page loads and shows the offer in
   `friend_gets`. If you can't confirm it, change nothing for that program and report it.
3. Update `friend_gets`/`faq` only where official sources show a change. Bump `last_verified` only
   for programs you actually verified today.
4. Look for new or ending bonus promotions in the official terms and report them.
5. Run `python3 build.py`. Exit 0 → commit and push. Non-zero → do not push; report why.
   Never delete an existing published page (POLICY.md rule 4).
6. Never post anywhere outside this repository.

End with a 3-line summary: verified, changed, needs owner's attention.
