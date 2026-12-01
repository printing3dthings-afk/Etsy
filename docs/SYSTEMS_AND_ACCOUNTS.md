# Systems and accounts map

Written by Greg, Dec 1, 2026 (America/Indianapolis). It records what exists, who runs it and the known gaps. No passwords, keys, prices or financial figures are recorded here; logins live in Scott's password vault. Nothing was changed on any account to write this. "Unknown" means it couldn't be confirmed from the repo docs or read-only connectors on Dec 1.

## Storefronts

| System | State | Runs it | Gaps |
|---|---|---|---|
| Payhip `payhip.com/OnBrandCraftz` | **Only live store.** Digital village files plus 4 physical listings published Dec 1 | Dilbert (Sales Lead), with Scott's approval | Native analytics show referrer sites only; GA4 connection unknown; listing thumbnails looked blank on the store grid Dec 1 (Dilbert checking) |
| Etsy shop | Down | Scott | Billing "payment failed" notice Dec 1; the links hub still shows Etsy as the start card |
| Marketplace | Off (Scott, Dec 1) | — | STATUS.md roles line still mentions it |
| TikTok Shop / Seller Center | Dormant (support mail only) | — | Not in use |

## Model and file platforms

| System | State | Runs it | Gaps |
|---|---|---|---|
| MakerWorld `@P3DT` (public) | Active; Snow Globe and Name Ring customizers live | Benson posts; Scott signs in | Benson can't sign in to @P3DT; inventory row overdue |
| MakerWorld `Sjack7` (test prints, private) | Active | Benson | Two accounts, so uploads can go to the wrong one |
| Printables | Exists | — | Counts unknown; not in the posting plan |
| Thangs, Cults | Sign-ups only | — | Dormant |
| Patreon OnBrandCraftz | 2 paid tiers + free; 0 paid members, 1 free (Dec 1) | Claude builds the content; Benson posts | Welcome pack Dec 7, buffer Dec 14; tier changes are Scott's call |
| Kit (email list + free village guide) | Exists | — | List size unknown; nobody owns it |

## Social

| Account | Runs it | Gaps |
|---|---|---|
| YouTube `@onbrandcraftz` | Benson | Browser-only posting legs back up |
| TikTok `@onbrandcraftz` (business) | Benson | Never fully signed in; near-zero plays |
| Instagram `@onbrandcraftz2026` | Benson | Follower count only visible signed in |
| Facebook Page (Reels only) | Benson | Low reach; reel backlog |
| Facebook Group "OnBrandCraftz Makers" | — | Dormant |
| Pinterest `@printing3dthings` | Benson (3 Payhip pins a day) | Analytics not captured; one pin muted for audio |
| X `@Onbrandcraftz` | Benson posts; Greg reads public data | Small audience |
| Muse links hub | Benson / Scott | Start card still points to Etsy |

## Affiliate programs (enrolled)
SUNLU, Overture, BIQU via Awin, Amazon Associates, 3D-Fuel via Shopify Collabs (approved Nov 30, unused), plus Affiliatly and Slice sign-ups. Overture marks affiliates inactive after 2 months with no activity. Using them in posts follows the disclosure rules; new programs or outreach need Scott.

## Work systems

| System | What it holds | Runs it | Gaps |
|---|---|---|---|
| GitHub `printing3dthings-afk/Etsy` (public) | Business workspace on `main`; Claude's designs on `claude/new-session-o245bl`; old app on `claude/etsy-automation-agents-WFAPU` | Greg, Claude, Benson | Default branch is the old app; 14 stale branches; 5 stale PRs; failing workflows flood mail. See `BRANCH_REPORT_2026-12-01.md` |
| GitHub `etsy-store` (private) | Money planning and private notes | Scott, Claude | — |
| GitHub `investing-` (private) | Unrelated to the business | Scott | — |
| Railway project | Two services from the old app branch: the app (with a data volume) and a relay | Nobody (paused for nonpayment Nov 30) | Last deploys failed in August. Nothing customer-facing depends on it. The Frank watchdog workflow and old automations point at it. The data volume should be backed up before any deletion |
| Outlook (business mailbox) | All platform, affiliate and billing mail; folders reorganized Dec 1 | Scott; Greg reads | About 2,000 unread alert mails from failing workflows |
| OneDrive | Personal folders; no OnBrandCraftz structure yet | Scott; Greg uploads big files | See `MEDIA_STORAGE_AND_LFS.md` |
| Password vault | Business logins; Railway keys backed up | Scott | Two-step login still to be turned on by Scott |
| Claude (Anthropic) scheduled session | Claude's 3 daily runs | Scott's Claude account | Restarts caused outages Nov 22–24 and Nov 28–Dec 1; "Claude Dispatch retires Dec 7" notice in the mailbox. Confirm the runs survive |
| Muse (Benson) | Posting and logging | Scott's Muse account | Posting relies on live approval cards that time out |
| Grok Bot (Greg, Dilbert) | CEO and Sales Lead agents, Scott's to-do Page | Scott | Dilbert has no file in this repo |

## Biggest gaps, in order
1. The old app branch is the GitHub default, and its failing workflows flood the mailbox.
2. Big media has no home outside Git, so uploads take hours.
3. Dilbert and Payhip state are not visible in STATUS.md.
4. Kit, Printables and the Facebook Group have no owner.
5. The links hub and bios still point at Etsy.
