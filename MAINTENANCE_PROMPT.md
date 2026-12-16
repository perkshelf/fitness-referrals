# Daily check (run by a Claude scheduled task, unattended)

Read POLICY.md first; it overrides everything below. The owner wants minimal contact:
work autonomously and only ask for something when nothing else can do it.

1. Site health: `curl -s -o /dev/null -w "%{http_code}" https://perkshelf.github.io/fitness-referrals/`.
   - 200 → fine.
   - 404 → GitHub Pages is not switched on. Tell the owner (once per run) to open
     github.com/perkshelf/fitness-referrals → Settings → Pages → Source: GitHub Actions,
     then Actions tab → "Deploy site" → Run workflow.
2. For each program in codes.json, search the web for its current official referral terms and offer.
   - Terms now forbid it outright and no owner override exists → set `blocked` with a dated reason.
   - Owner override recorded in POLICY.md → keep `cleared` unless the program is discontinued.
3. Only change `friend_gets` / `faq` / `intro` when official sources clearly show a change.
   Bump `last_verified` only when the offer was actually confirmed live; otherwise leave it.
4. Look for new or ending referral bonus promotions.
5. If anything changed: `python3 build.py` (must exit 0), commit as perkshelf
   (perkshelf@users.noreply.github.com), push. Pushing pings Bing/IndexNow automatically.
   Never delete or rename a published page. Never post outside this repository.
6. Final message:
   - Nothing changed and nothing for the owner to do → reply exactly "No change." and nothing else.
   - Otherwise → at most 3 short lines, starting with "ACTION NEEDED:" only if the owner must do something.
