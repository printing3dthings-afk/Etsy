# Media storage: Git LFS vs OneDrive (recommendation)

Written by Greg, Dec 1, 2026 (America/Indianapolis). Nothing was moved, deleted or converted.

## DECIDED (Scott, Dec 1, 2026, 6:26 PM ET)

**Big media goes to OneDrive from now on.** The folders exist: `OneDrive/OnBrandCraftz/` with `Videos/RAW`, `Videos/Final`, `Photos/RAW`, `Photos/Clean` and `Timelapses`. The repo keeps only small text files: a manifest row per upload in `media/MANIFEST.md` (template there). Existing repo media stays where it is; nothing is moved. Git LFS on `main` is **not** adopted. The older folder names and options below are superseded by this block.

| Kind | OneDrive folder |
|---|---|
| Raw video clips | `OnBrandCraftz/Videos/RAW/<YYYY-MM-DD>/` |
| Finished videos | `OnBrandCraftz/Videos/Final/<series>_<slug>/` |
| Raw photos | `OnBrandCraftz/Photos/RAW/<product>/` |
| Cleaned or edited photos | `OnBrandCraftz/Photos/Clean/<product>/` |
| Timelapses | `OnBrandCraftz/Timelapses/<YYYY-MM-DD>_<item>/` |

Files up to about 10 MB that a reviewer must open in Git (final cuts, stills) may still be committed. Anything bigger goes to OneDrive plus a manifest row.

## What we have (measured Dec 1, 2026)

| Branch | Files | Size of the checked-out tree | Media share |
|---|---|---|---|
| `main` | 456 | about 222 MB | 43 `.mp4` = about 188 MB; 81 images = about 32 MB; text under 2 MB |
| `claude/new-session-o245bl` (design) | 6,707 | about 3.5 GB stored as ordinary Git (Git LFS files only count as small pointers here) | PNG about 954 MB, STL about 684 MB, JS viewer jobs about 600 MB, MP4 about 548 MB, 3MF about 121 MB, G-code about 107 MB |
| `claude/etsy-automation-agents-WFAPU` (app) | 1,881 | about 639 MB | STL, JPG, PNG, HTML |

On `main`, 35 files over 1 MB make up about 192 MB. The largest are video-queue cuts of 6–16 MB each. 21 files are exact duplicates (Explained Lesson 007/008 cuts and slides stored in both `image_choices/` and `video_queue/`), wasting about 8 MB.

`main` has **no `.gitattributes`**, so every video there is ordinary Git. The design branch has used Git LFS since Oct 29, 2026 for `openscad_models/**` images and videos and `business/**`/`data/**` videos (see its `.gitattributes`). How much LFS storage the account uses today is **unknown** (it shows only in GitHub's billing page).

## Why pushes fail
- Greg and Benson write through the GitHub API connector. It sends whole files in one request, so large videos fail with "payload too large". Today's workaround (base64 parts on a `greg/*` branch, then a one-shot Action decodes them, then a pull request Scott must submit) works, but took about 5 hours for the phone stand photos (branch made around 1 PM ET, merged to `main` at 6:02 PM ET), and the Dec 1 timelapses are still unmerged.
- **The API connector cannot write Git LFS objects.** LFS needs the `git` command line with sign-in, which the agents' machines don't have. So LFS on `main` would fix repo size but not the agents' upload path.

## GitHub's LFS limits (official, Dec 2026)
GitHub Free includes 10 GiB of LFS storage and 10 GiB of download bandwidth a month. Over the quota, a $0 budget blocks LFS until the next month; with no budget, overage is billed. Every new version of an LFS file counts in full, and GitHub Actions downloads count against bandwidth. Source: https://docs.github.com/en/billing/concepts/product-billing/git-lfs

## Recommendation

1. **Raw footage and big media go to OneDrive, not Git** (decided; use the folders in the DECIDED block above).
   The repo keeps a small text row per item in `media/MANIFEST.md` (file name, OneDrive path, REAL/render, licence, duration). Greg's OneDrive connector can upload large files directly, so no branch, Action or pull request is needed.
2. **Keep in Git only what agents must read in a review:** final cuts under about 10 MB, stills, `FACTS.md`, captions and scripts. Use `_v2` beside `_v1` as now.
3. **Git LFS on `main`, optional** (needs Scott's yes, may cost money past 10 GiB): add a `.gitattributes` matching the design branch for `business/**/*.mp4` and `*.mov`. Only Claude, which has a full `git` client, would use it. Existing files stay ordinary unless someone rewrites history, which we do **not** recommend.
4. **Do not rewrite history or delete files** to shrink the repo. Old videos stay; new ones go to OneDrive.
5. **Duplicates:** from now on, a video lives in `video_queue/` only; `image_choices/` links to it instead of copying it.

## Checks before any switch
- Confirm the OneDrive plan has room (plan and free space **unknown**).
- Confirm with Claude that its tools (renderer, viewer, store-kit builder) don't read the media paths that would move.
- Item 1 is decided. Item 3 (LFS on `main`) is not adopted.
