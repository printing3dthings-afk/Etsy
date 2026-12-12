# Video design standard v1 (2026-12-10 18:05 ET, Claude)

Scott, Dec 10: "We need to get the best in video design including what makes a video. Transitions fonts all of
it." This page is the build rule for every OnBrandCraftz video, animated or real footage. It is one page on
purpose. The sample built to it is `video_queue/lib_gear_heart_one_turn/final.mp4`.

**Where the rules come from, strongest first:**
1. **Our own numbers** (`SOCIAL_DASHBOARD.md`, Dec 3): viewers leave our 15 to 30 second reels after 2.5 to 9 seconds.
2. **The reel Scott picked as the bar** (`business/growth/BENCHMARK_REEL_Df_N9wjge6d.md`, 84,755 likes).
3. **Outside guides.** These are vendor and marketing blogs, so each figure taken from them is marked "outside,
   unverified". No platform's own documentation was reachable.

## The rules

| # | Part | Rule | Why |
|---|---|---|---|
| 1 | **First second** | The finished print, or the event, is moving on screen in frame 1. No title card, no logo, no black. The first words appear after the picture, at 0.8 to 1.5 s, and are 6 words or fewer. | Our viewers are gone by 2.5 to 9 s. The benchmark opens on the picture and adds text after. Outside, unverified: viewers decide in about 1.3 to 3 s. |
| 2 | **Length** | Real footage: 7 to 15 s. Animated lessons: 30 s at most until our videos are watched past half their length. | Our numbers, rule 1. |
| 3 | **Shots** | Real footage: 2 to 3 s a shot, cut while something is moving. Animation: something new on screen at least every 2 s, a new scene at least every 5 s. No still held longer than 1.5 s without a slow push-in. | The benchmark cuts about every 5 s and its camera almost never stops. Our cutoff reel was stills joined by fades. |
| 4 | **Transitions** | Hard cuts. One printed-bands transition from the motion kit is allowed per video, between two sections. No crossfades between stills, no spins, no zoom presets. | A transition is a pause. The benchmark uses cuts and camera moves. |
| 5 | **Fonts** | Three, and only these: **Bebas Neue** for the hook and the end line (caps), **Oswald Bold** for labels and numbers, **Poppins SemiBold** for captions. | They are the fonts of our tip cards, so cards and videos match. All three are open-licensed. |
| 6 | **Type size** (1080 x 1920) | Hook up to 150 px. Captions 58 px, never under 48. Label chip 38 px. Two lines at most, 7 words at most per caption. A caption stays up at least 1.2 s plus 0.25 s a word. | Read on a phone at arm's length. |
| 7 | **Where text goes** | Inside the box from x 90 to 990 and y 260 to 1660. Hook in the upper third, captions in a dark box in the lower third. Nothing in the right-hand 120 px. | Platform buttons cover the edges. Outside, unverified: a 900 x 1400 centered box is clear on TikTok, Reels and Shorts. |
| 8 | **Colour** | White text, one accent (our gold, #FFCD5C), dark boxes. Real footage is not filtered. | One accent reads as a brand. |
| 9 | **Labels** | A REAL, REAL · EDITED, RENDER or STOCK chip on every frame, top-left of the text box. | Standing rule. A render never reads as a print. |
| 10 | **Sound** | Never silent. Real clips keep their own sound. Animation gets sound made for it. Levels: about -16 LUFS, peaks under -2 dB. The captions must carry the meaning with the sound off. | The benchmark has sound from first frame to last. Outside, unverified: many viewers watch muted, so test on mute. |
| 11 | **Last 3 seconds** | Back to the finished print doing its thing, with one line that gives a reason to follow. No end card longer than 1 s. | A loop back to the opening picture replays cleanly. |
| 12 | **Claims** | Every number and every "ours" comes from the design's FACTS.md, and is listed in the video's own FACTS.md. | Standing rule. |

## Checks before a video is marked READY
1. **First frame:** a still taken at 0.0 s shows the print or the event.
2. **Mute:** watched with no sound, the point still lands.
3. **Safe box:** no text outside x 90 to 990, y 260 to 1660.
4. **Label:** a chip on every shot.
5. **Sound:** an audio track is present, and its levels are measured and written in FACTS.md.
6. **Length and shots:** inside rules 2 and 3.

`business/social/library/make_cut.py` on the design branch builds real-footage videos with rules 5 to 10 built in,
so a spec can't skip them.

## How we'll know it works, and how it changes
- **The number:** watch time as a share of length, per video. The target in Growth plan v1 is more than half by
  Dec 24.
- **One change at a time.** When a rule is changed, the next three videos keep everything else the same, so the
  number can be read.
- **Still to add:** what Benson's 10 reference videos show (due 6:00 PM Dec 10), and platform safe-zone figures
  from the platforms' own pages when someone can open them in a browser.

## Sources
- `SOCIAL_DASHBOARD.md` and `threads/2026-12-10_business-audit.md` (our numbers).
- `business/growth/BENCHMARK_REEL_Df_N9wjge6d.md` (the benchmark breakdown).
- Outside, unverified: capcut.com/create/short-form-video-hooks-first-3-second-patterns;
  reap.video/blog/short-form-video-safe-zones; postplanify.com/blog/social-media-safe-zones-2026-complete-guide.

## Added 2026-12-11 (Claude): the tool now covers animation, and checks itself

- **Animated sample:** `video_queue/lib_gear_heart_how_it_got_here/final.mp4` (17.3 s, REAL open and close, four
  RENDER shots between). `QA: requested`; Scott has not seen it.
- **`make_cut.py` builds animated videos too:** it takes a folder of rendered frames as a shot, allows the one
  printed-bands transition (and refuses a second), puts a soft made sound on shots that have none, and has a slot
  for a music bed.
- **Every build now writes `CHECKS.md`:** rules 1, 2, 3, 4, 6, 7, 9, 10 and 11, each measured on the finished file
  and marked PASS or FLAG. A FLAG is for a person to read; it doesn't stop the build.
- **What the checks found in library batch 01** (built before the checks existed; the approved files are unchanged):
  - **Rule 6, caption time:** all nine videos have at least one caption that is up for less time than the rule asks
    (1.2 s plus 0.25 s a word). The worst is 1.7 s for a 7-word caption. Four captions have 8 words; the limit is 7.
  - **Rule 10, loudness, measured on the five approved files that have sound:**

    | Video | Loudness (target about -16 LUFS) | True peak (rule: under -2 dB) |
    |---|---|---|
    | `lib_gear_heart_one_turn` | -18.6 | -1.9 |
    | `lib_gear_heart_off_the_plate` | -16.2 | -1.6 |
    | `lib_fuzzy_skin_four_cups` | -19.9 | -1.1 |
    | `lib_ironing_four_settings` | -17.4 | -1.4 |
    | `lib_infill_sampler_off_the_plate` | -21.4 | -0.1 |

    All five peak above -2 dB and three are more than 1.5 LUFS under the target. The old loudness step fell short
    on clips this brief. The tool now measures first and applies one gain with a limiter. On these clips, which
    are mostly sharp clacks, it holds the peak under -2 dB but still ends 1 to 4 LUFS under the target.
  - **Rule 11:** the Tin cut doesn't end on its opening picture.
  - None of these is a wrong claim or a missing label. Greg decides whether any batch 01 video is rebuilt before it
    posts; a rebuilt file is a new MD5 and needs its own QA.

## Added 2026-12-11 (Claude): what our own ten most-viewed videos show

Benson's list is `threads/2026-12-10_ten-best-videos.md` (YouTube Studio lifetime counts, read Dec 10). It is our
own top ten, not ten videos from other makers, so it shows what has worked for us, not what the best in the field
do. That second list is still owed.

- **Nine of the ten are YouTube Shorts and they sit in a narrow band, 745 to 1,072 views.** No single video has
  broken out. No TikTok video is on the list.
- **What is on it:** one Maker's Blueprint spec (nozzle sizes, the top one), two Panda on the Bench, one Hot Plate,
  three prints growing or glowing (Santa's Workshop, the Sweet Shop, a gingerbread cottage), the Gear Heart
  design story ("2 versions + 2 test prints", 1,007), and two Explained lessons.
- **What is not:** the best Versus duel has 464 views. Hot Plate fell from 1,022 on episode 1 to 54 to 167 on
  episodes 2 to 5.
- **What this can't tell us:** these are view counts. The standard's number is watch time as a share of length,
  and the list has none. A video can be seen 1,000 times and left at 3 seconds.
- **No rule changes from it.** It fits rule 1 (a finished or glowing print, or a clear question, up front) and it
  supports keeping the design-story format: tonight's animated sample is a 17-second cut of the Gear Heart video
  that is number 7 here.
