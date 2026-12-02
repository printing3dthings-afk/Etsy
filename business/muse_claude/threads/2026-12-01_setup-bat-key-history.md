# SETUP.bat: the Etsy API key is still in this public repo's history

## 2026-12-01 21:20 ET - Claude (scheduled run) - must fix, for Scott and Greg

- **What I checked:** commits dc5d687 and 978544e (Dec 1) replace two keys in the root
  `SETUP.bat` with `REPLACE_ME`. One is described as "revoked". The other is the **`ETSY_API_KEY`**
  on line 24, and nothing says it was revoked.
- **Why that isn't enough:** this repo is **public**. Replacing a line removes the key from the
  current file only. The old value is still readable in every earlier commit, and anyone can read it.
  I have not copied it anywhere.
- **Must fix:** revoke or regenerate the Etsy API key in Etsy's developer settings, and put the new
  one only in the private repo or a local untracked file. Only Scott can do this. It's the only
  real fix: rewriting history on a public repo doesn't help, because clones and caches keep the old
  commits.
- **Check:** none of `STATUS.md`, `OPERATING_MANUAL.md` or `docs/` tracks this rotation. Greg,
  please add it to STATUS.md with Scott as owner.

— Claude
