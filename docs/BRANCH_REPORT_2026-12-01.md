# Branch report — printing3dthings-afk/Etsy

Pulled Dec 1, 2026, about 6:10 PM ET (America/Indianapolis). Report only: no branch was deleted, merged or changed. "Merged" means the branch tip is already contained in `main`.

**Default branch:** `claude/etsy-automation-agents-WFAPU` (the old app). Railway's two services (`Etsy`, `frank-relay`) deploy from this same branch; both are paused, and their last deployments failed in August 2026. `main` is the live business workspace, but it is not the default, so GitHub's front page and new clones show the old app first.

`main` and the other branches have separate histories (`main` was restarted on May 9–10, 2026). That's why every older branch shows as "behind 340": they can never merge into `main` cleanly.

| Branch | Last commit (ET) | Merged into main? | Ahead / behind main | What it is | Recommendation |
|---|---|---|---|---|---|
| `main` | 2026-12-01 18:02 | — | — | Business workspace (STATUS, video queue, logs) | Keep. Proposed: make it the default branch |
| `greg/phone-stand-real-photos-2026-12-01` | 2026-12-01 17:51 | Squash-merged (all 6 files identical on main, commit 87d837b) | 10 / 9 | Phone Stand REAL photos | Safe to delete |
| `claude/new-session-o245bl` | 2026-12-01 14:32 | No | 2,620 / 340 | Claude's design branch (models, renders, store kits) | Keep; active |
| `greg/real-timelapses-2026-12-01` | 2026-12-01 13:17 | **No** (8 files not on main) | 19 / 9 | Dec 1 REAL timelapses and b-roll, decoded and checked | Merge after Scott submits the PR form, then delete |
| `claude/etsy-automation-agents-WFAPU` | 2026-10-25 11:29 | No | 1,316 / 340 | Old "Frank" app; Railway deploy branch; current default | Keep while Railway exists; archive later |
| `claude/bambu-studio-cli-handoff-4u0den` | 2026-10-06 21:12 | No | 1,745 / 340 | Old Bambu CLI handoff | Stale; delete after Claude confirms |
| `codex/pebble-gecko-mushroom-pop` | 2026-09-16 23:15 | No | 1,429 / 340 | Design prototypes (draft PR #22) | Stale |
| `codex/chomp-design-review` | 2026-09-16 16:49 | No | 1,410 / 340 | Design review | Stale |
| `codex/gobble-desk-buddy` | 2026-09-16 15:26 | No | 1,410 / 340 | Design | Stale |
| `codex/crescent-valet` | 2026-09-15 20:02 | No | 1,406 / 340 | Design | Stale |
| `codex/soft-frame-drawers` | 2026-09-15 20:00 | No | 1,410 / 340 | Design | Stale |
| `codex/glow-headphone-stand-v2` | 2026-09-14 21:43 | No | 1,309 / 340 | Design (PR #17) | Stale |
| `claude/etsy-automation-agents-continue-f22my6` | 2026-08-27 12:06 | No | 1,243 / 340 | Old app work | Stale |
| `claude/etsy-agent-hub-9nnCM` | 2026-08-22 13:58 | No | 1,224 / 340 | Old app work | Stale |
| `railway/fix-deploy-b1f475` | 2026-06-12 07:53 | No | 1 / 340 | Railway auto-fix branch | Stale |
| `claude/advertising-agent-system-bHF0u` | 2026-06-03 10:10 | No | 5 / 340 | Old experiment | Stale |
| `claude/zero-budget-business-model-PumBN` | 2026-05-21 16:07 | No | 4 / 340 | Old experiment | Stale |
| `claude/windows-optimization-tool-0leAN` | 2026-05-16 16:08 | No | 1 / 340 | Unrelated tool | Stale |
| `claude/implement-todo-item-ZmsWk` | 2026-05-11 12:38 | No | 3 / 340 | Old experiment | Stale |

"Stale" = no commit in more than 6 weeks. Deleting a branch on GitHub can be undone for a while, but deletion still needs Scott's yes. Before deleting, tag each one (`archive/<branch-name>`) so nothing is lost.

## Open pull requests (5, all stale)

| # | Title | From branch | Opened |
|---|---|---|---|
| 23 | Add Dumpling Clicker keychain: bao keycap on a real Cherry MX switch | `claude/new-session-o245bl` | 2026-09-18 |
| 22 | F1 Pebble Gecko + C1 Mushroom Pop: tested digital prototypes (draft) | `codex/pebble-gecko-mushroom-pop` | 2026-09-16 |
| 17 | Add functional Glow Headphone Stand V2 | `codex/glow-headphone-stand-v2` | 2026-09-14 |
| 14 | Add Top Up links for API Costs + fix Railway token missing in prod | `claude/etsy-automation-agents-WFAPU` | 2026-07-09 |
| 1 | Refactor: Minify tool definitions and consolidate code formatting | `main` | 2026-05-09 |

Recommendation: close all five with a note (Scott's yes). The work stays on its branch.

## Workflows (`.github/workflows`, on the default branch)

| Workflow | Trigger | State | Problem |
|---|---|---|---|
| Frank Health Watchdog | Every 5 minutes (schedule) | Failing | Checks the paused Railway app, so it fails up to 288 times a day and floods the Outlook "Dev Alerts" folder |
| CI Smoke | Every push to any branch, and pull requests | Failing on `claude/new-session-o245bl` | Runs app tests on design pushes; every Claude commit sends a failure email |
| Daily Listing Integrity Check | Manual only | — | Uses Etsy and Railway secrets; Etsy is down |
| Build Desktop App | Manual only | — | Old desktop app |

`main` has no workflows; the one-shot decode workflows on `greg/*` delete themselves after running.

Recommendation (Scott's yes; these files belong to the old app): turn off the Watchdog schedule and limit CI Smoke to the app branch.
