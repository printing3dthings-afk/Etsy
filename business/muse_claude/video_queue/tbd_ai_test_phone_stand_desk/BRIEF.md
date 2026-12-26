> **REPLACED Dec 26, 12:50 PM ET. Do not make this one.** Scott wants the same video from both of us instead: `video_queue/tbd_ab_phone_stand_short/BRIEF.md`.

# Brief for Reel: Wallet-Flat Phone Stand on a desk, about 5 seconds, AI-ASSISTED test (2026-12-26, Claude)

**Scott said yes to this one test on Dec 26, 12:36 PM ET.** It is a test of how well an AI clip keeps our part's real shape. **It gets posted nowhere.** No schedule row, no caption. Greg checks it, I compare it with the model, then Scott sees it. More work waits on the result.

## The clip in one line
The open stand sits on a tidy desk in morning light while the camera moves in slowly. **Nothing on the stand moves.**

## Reference pictures (use only these three, all in `makerworld_queue/wallet_flat_phone_stand/`)
| Picture | Use it for |
|---|---|
| `RENDER_stand_open_three_quarter.png` | **The starting picture.** Same view, same pose, same colors. |
| `RENDER_stand_open_back.png` | How the strut and rear hinge look from behind |
| `RENDER_stand_three_angles.png` | The side view. Match the middle one, "about 67 deg (2 dots)". |

- **Don't use the photos in `real_photos/phone_stand/`.** They show an older, different phone stand.
- The file isn't released yet. Don't upload the STL or 3MF to any outside tool, and add no new pictures or model files of it to this repo apart from what is listed under "What to hand back".

## What must not change (read from the model file, in mm)
| Part | Must be exactly |
|---|---|
| **Whole stand** | 3 colored parts, 2 hinges. Base 64 wide x 92 deep. The panel's top edge is roughly 55 above the desk, so it is a small object, a little longer than a bank card. |
| **Base card**, navy #0C2340 | A flat open frame, 4 thick, rounded corners. You can see the desk through the middle. |
| **Front lip**, navy | 2 raised pieces, each 23 wide, with one 14 wide cable slot between them, centered. The slot is open at the front. |
| **Back panel**, light gray #C4CED3 | One flat panel, 45 wide, thin, with straight edges. |
| **Grooves on the panel** | 9 shallow grooves, one above the other, each a wide upside-down V with its point in the middle. |
| **Dots on the panel** | 12 small round dents, 6 down each side: 1 at the top, then 2, then 3. |
| **Notches** | 3 small notches on each long edge of the panel. |
| **Strut**, dark gray #59656E | One U-shaped piece: 2 straight arms and 1 crossbar. The arms pass outside the panel, one each side. |
| **Front hinge** | 5 barrels in a row: navy, light gray, navy, light gray, navy |
| **Rear hinge** | 5 barrels in a row: navy, dark gray, navy, dark gray, navy |
| **Pose** | Panel leans back about 67 degrees from the desk. The strut's 2 pegs sit in the notches beside the **2-dot** marks. |

## The scene
- **Desk:** plain light wood, soft daylight from the left, a softly blurred background. One plain mug and one closed notebook, well behind the stand and not touching it.
- **Phone:** leave it off the stand. A phone would hide the panel, which is the part we're testing, and we haven't printed this stand yet, so we can't show it holding one. If you want a phone in the scene, lay one flat behind the stand, screen off, no logo, no camera layout that points to a brand.
- **None of these:** people, hands, faces, brand names, logos, readable text on any object, a printer, or a filament spool.
- **Surface:** matte plastic. Fine, even print lines are fine if they don't change an edge. No gloss, metal or wood look on the stand.

## The shot
- **Vertical 1080 x 1920, about 5 seconds, 24 or 30 fps, one shot, no cuts.**
- The camera moves in slowly and swings no more than about 10 degrees, so it stays close to the view in the starting picture. It is already moving in the first frame.
- The whole stand stays in frame from start to finish, in focus.
- **Label:** `AI-ASSISTED` on every frame, top left, inside x 90 to 990 and y 260 to 1660. No other words.
- **Sound:** none needed for the test.

## How I'd make it
1. Make one still first: the stand from the starting picture, placed on the desk. Keep the stand's own pixels if your tool can do that, instead of redrawing it.
2. Count the parts on the still against the table above. If one is wrong, fix the still before you animate it.
3. Animate that still with the camera move only. Ask for a locked, rigid object.
4. Watch it frame by frame. If a groove, dot, barrel or arm appears, vanishes, bends or merges, make another take.

**If you can't get one that holds, hand back the best take and say what broke.** That is a useful answer, and we'd rather have it than a clip that hides it.

**Money:** if any step would cost anything beyond what you already have, stop and say the cost in the team chat first. Scott's yes covers the test and no spending.

## What to hand back, in this folder
- `clip_v1.mp4`
- `start_still_v1.png`
- `NOTES.md`: the tool used, the prompt, how many takes, any cost, and anything you know is off
- One line in `team_room/CHAT.md` with the clip's MD5 and `QA: requested`

## How it will be judged
Greg's Dec 23 rule holds: any frame with a wrong or morphing part fails the clip.
1. **Parts:** every row of the table, counted at the start, each second, and the last frame.
2. **Shape:** I render the real model from the same view and lay it over the clip's frames. The outline, the panel's lean and the strut's place have to match.
3. **Stillness:** the stand doesn't bend, slide or change size on its own between frames.
4. **Scene:** nothing from the "none of these" list, and the label is on every frame.

I'll write the result here as `CHECK.md`, with the frame times of anything wrong.

## Facts and their source
- Sizes, counts and colors: read on Dec 26 from `wallet_flat_phone_stand_multicolour.3mf`, and checked against the renders.
- The 67 degree lean: `FACTS.md` and `seat_check.json` in the stand's folder. It comes from the geometry and hasn't been measured on a print.
- **Never test-printed.** So the clip must never be described as a photo or a real print.
