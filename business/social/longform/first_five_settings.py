"""Long video: "First 5 Settings Every New 3D Printer Owner Should Test" (Greg, 2026-12-23, for Sat Dec 26).

The list longform.py builds from: each LINE is what Benson voices and the shots under it. Every
number here is from a test pack or fact sheet already through QA; the video's FACTS.md maps each
line to its source. Clips play once at their own speed. Nothing here is stock footage or AI.
"""
TITLE = "First 5 Settings Every New 3D Printer Owner Should Test"

T = "openscad_models/test_prints/"
L = "business/social/library/sources/"
BOXES = T + "infill_sampler/real/03_black_boxes_off_plate_clip.mov"            # 14.8 s, phone, portrait
BOXES_TOP = T + "infill_sampler/real/01_black_open_boxes_top_down.jpg"
BOXES_ANGLE = T + "infill_sampler/real/02_black_open_boxes_angle.jpg"
BOXES_TL = T + "infill_sampler/real/04_chamber_timelapse_2026-11-24.mp4"       # 2.4 s, chamber camera
CUPS = T + "fuzzy_skin_sampler/real/03_cups_off_plate_clip.mov"                # 11.6 s
CUPS_PHOTO = T + "fuzzy_skin_sampler/real/01_four_cups_on_plate_2026-11-26.jpg"
CUPS_TL = T + "fuzzy_skin_sampler/real/02_chamber_timelapse_2026-11-26.mp4"    # 8.7 s
TILES = "business/social/blueprint_ironing/real/ironing_tiles_pop_off_2026-11-21.mov"   # 7.6 s
TILES_PHOTO = "business/social/blueprint_ironing/real/ironing_tiles_on_plate_2026-11-21.jpg"
TILES_TL = "business/social/blueprint_ironing/real/ironing_tiles_timelapse_2026-11-21.mp4"  # 1.25 s
STAND_TL = "openscad_models/real_timelapses/phone_stand_2026-11-21.mp4"        # 5.0 s
BRIDGE_BUILD = L + "blueprint_bridging_span_v2/bridge_build_steady_REAL.mp4"   # 5.9 s
BRIDGE_DONE = L + "blueprint_bridging_span_v2/bridge_bridges_steady_REAL.mp4"  # 2.8 s
BRIDGE_TL = "openscad_models/real_timelapses/bridge_test_2026-11-22.mp4"       # 3.5 s
TOKEN = L + "blueprint_layer_height/token_{}_RENDER.jpg"
ALL_BOXES, G5, G40 = (L + "blueprint_infill_percent/" + n for n in ("all_boxes.jpg", "gyroid_5_box.jpg", "gyroid_40_box.jpg"))
BOTH, GRID, LIGHTNING = (L + "versus_grid_vs_lightning/" + n for n in ("both_boxes.jpg", "grid_box.jpg", "lightning_box.jpg"))


def split(src, dur, title, facts=(), kicker=None, label="REAL", start=0, focus=(0.5, 0.5), fact_at=None, what=None, zoom=1.0):
    return dict(kind="split", src=src, dur=dur, title=title, facts=list(facts), kicker=kicker, label=label, start=start,
                focus=focus, fact_at=fact_at, zoom=zoom, what=what or title.replace("\n", " "))


def full(src, dur, text=None, start=0, label="REAL", what="printer footage"):
    return dict(kind="full", src=src, dur=dur, text=text, start=start, label=label, what=what)


def bars(dur, title, sub, rows, foot, gold=-1, step=2.2, first=1.0, span=1.0):
    return dict(kind="bars", dur=dur, title=title, sub=sub, rows=rows, foot=foot, gold=gold, step=step, first=first, span=span,
                label="DIAGRAM", what="chart: " + title)


GAPS = ["10 mm", "20 mm", "30 mm", "40 mm", "50 mm", "60 mm"]

LINES = [
    dict(chapter="Five settings to test first",
         say="New printer? Before you print anything big, test five settings. We printed or sliced each of these "
             "ourselves, on our own Bambu P1S, and we'll show you what changed and what didn't. Two of the test files are free.",
         shots=[dict(kind="triptych", dur=6.0, srcs=[(BOXES, 6.0), (CUPS, 1.2), (TILES, 0.3)], label="REAL",
                     text="5 settings to test\non a new printer", text_at=1.0, what="our test prints coming off the plate"),
                full(STAND_TL, 5.0, "Printed or sliced on our own P1S"),
                full(CUPS_TL, 4.5, "Two of the test files are free"),
                full(BRIDGE_BUILD, 4.6)]),
    dict(say="Why test? Slicer defaults are a starting point, and every change costs something: time, plastic or surface. "
             "A small test print shows you the trade before a long print does.",
         shots=[full(BRIDGE_TL, 3.5, "Why test first?"),
                split(BOXES_TOP, 6.0, "Every setting\nis a trade", ["Time", "Plastic", "Surface"], kicker="Why test"),
                split(CUPS_PHOTO, 6.0, "Small test\nfirst", ["It shows the trade before a long print does"], kicker="Why test",
                      focus=(0.5, 0.72), zoom=1.5)]),

    # 1 ------------------------------------------------------------------------------------------
    dict(chapter="1. Layer height",
         say="Setting one: layer height. It's how thick each layer is. Thinner layers take more passes to build the same "
             "part, so the print takes longer.",
         shots=[split(TOKEN.format("three_quarter"), 7.2, "Layer\nheight", ["How thick each layer is"], kicker="Setting 1", label="RENDER"),
                split(TOKEN.format("front"), 7.2, "Layer\nheight", ["How thick each layer is", "Thinner layers, more passes", "More passes, longer print"],
                      kicker="Setting 1", label="RENDER", fact_at=[0.0, 1.0, 3.6])]),
    dict(say="We sliced one small part at five layer heights and changed nothing else. At 0.08 millimeters, the slicer "
             "says 38 minutes. At 0.20, the standard setting, 19 minutes. Half the time.",
         shots=[bars(17.5, "One part, five layer heights", "Our Bambu Studio slices for a P1S. Only the layer height changed.",
                     [("0.08 mm", "38 min", 1.0, ""), ("0.12 mm", "27 min", 0.72, ""), ("0.16 mm", "22 min", 0.58, ""),
                      ("0.20 mm", "19 min", 0.49, "the stock Standard height"), ("0.28 mm", "17 min", 0.44, "")],
                     "Sliced times, not timed prints. This test has not been printed yet.", gold=3)]),
    dict(say="Going thicker than standard barely helped. 0.28 saved under two minutes. And all five used about the same "
             "plastic, 13 to 15 grams. These are sliced times, not timed prints, and we haven't printed this one yet. So "
             "test it on a part you care about, and look at the surface yourself.",
         shots=[split(TOKEN.format("top"), 9.0, "Thicker\nbarely helped", ["0.28 mm saved under 2 minutes", "All five sliced at 13 to 15 g"],
                      kicker="Our slices", label="RENDER"),
                split(TOKEN.format("high"), 9.0, "Sliced,\nnot printed", ["These are the slicer's times", "We have not printed this test yet"],
                      kicker="Read this", label="RENDER"),
                full(STAND_TL, 5.0, "Test it on a part you care about", what="our printer at work on a different part"),
                split(TOKEN.format("three_quarter"), 3.6, "Look at\nthe surface", [], kicker="Then", label="RENDER")]),
    dict(say="To try it: pick one small part, slice it at 0.12, 0.20 and 0.28, and print all three. Then compare them side "
             "by side under one light.",
         shots=[split(TOKEN.format("front"), 13.5, "Three\nslices", ["Pick one small part", "Slice it at 0.12, 0.20 and 0.28",
                                                                       "Print all three and compare under one light"],
                      kicker="Try it", label="RENDER", fact_at=[1.0, 4.0, 8.0])]),

    # 2 ------------------------------------------------------------------------------------------
    dict(chapter="2. Infill percent",
         say="Setting two: infill percent. It's how much of the inside gets filled. We printed seven open boxes, so you "
             "can see inside.",
         shots=[split(BOXES, 5.5, "Infill\npercent", ["How much of the inside is filled"], kicker="Setting 2", start=0.4),
                split(ALL_BOXES, 6.6, "Infill\npercent", ["How much of the inside is filled", "Seven open boxes", "No top, so the infill shows"],
                      kicker="Setting 2", fact_at=[0.0, 1.0, 3.4])]),
    dict(say="This is gyroid infill at 5 percent. This is 40. In our sliced file, the 40 percent box laid down 2.6 times "
             "the plastic of the 5 percent box, in the same slice of height.",
         shots=[split(G5, 5.8, "5%", ["The box with the largest cells"], kicker="Gyroid infill"),
                split(G40, 5.8, "40%", ["The box with the smallest cells"], kicker="Gyroid infill"),
                split(BOXES_ANGLE, 6.2, "2.6x", ["40% laid down 2.6 times the plastic of 5%", "Same 2 mm of height"], kicker="Our slice")]),
    dict(say="10 percent used about a fifth more than 5. 15 percent, about half again more. We did not test strength, so "
             "we won't tell you which is strong enough. Print the range and feel the difference yourself.",
         shots=[bars(18.5, "What infill percent costs", "Plastic laid down in the same 2 mm of height, from our sliced file.",
                     [("Gyroid 5%", "1x", 0.39, "7,054 mm"), ("Gyroid 10%", "1.2x", 0.466, "8,422 mm"), ("Gyroid 15%", "1.5x", 0.579, "10,460 mm"),
                      ("Gyroid 20%", "1.7x", 0.661, "11,950 mm"), ("Gyroid 40%", "2.6x", 1.0, "18,077 mm")],
                     "Every figure includes the same three walls. Strength was not tested.", gold=4, step=2.4)]),
    dict(say="To try it: print one small box at 5, 15 and 40 percent with the top left off, so you can see inside. That's "
             "what our sampler does.",
         shots=[split(BOXES, 6.4, "Print\nthe range", ["One small box at 5, 15 and 40%"], kicker="Try it", start=6.0),
                split(BOXES_TOP, 7.4, "Print\nthe range", ["One small box at 5, 15 and 40%", "Leave the top off, so you can see in",
                                                            "That is what our sampler does"], kicker="Try it", fact_at=[0.0, 1.0, 4.0])]),

    # 3 ------------------------------------------------------------------------------------------
    dict(chapter="3. Infill pattern",
         say="Setting three: infill pattern. Same 15 percent, two patterns. Grid is straight crossing lines. Lightning is "
             "the uneven branches.",
         shots=[full(BOXES_TL, 2.4, "Setting 3: infill pattern", what="the infill sampler printing"),
                split(BOTH, 4.0, "Infill\npattern", ["Same 15%, two patterns"], kicker="Setting 3"),
                split(GRID, 3.4, "Grid", ["Straight crossing lines"], kicker="15% infill"),
                split(LIGHTNING, 3.4, "Lightning", ["Uneven branches"], kicker="15% infill")]),
    dict(say="In our slice, lightning used 41 percent less plastic than grid, the least of all seven boxes. Grid used 9 "
             "percent more than gyroid at the same 15 percent. Again, that is plastic, not strength.",
         shots=[bars(18.0, "Same 15%, three patterns", "Plastic laid down in the same 2 mm of height, from our sliced file.",
                     [("Grid", "11,417 mm", 1.0, "9% more than gyroid"), ("Gyroid", "10,460 mm", 0.916, ""),
                      ("Lightning", "6,714 mm", 0.588, "41% less than grid: the least of all seven boxes")],
                     "This is plastic used. It is not a strength test.", gold=2, step=3.2)]),
    dict(say="To try it: keep the percent the same and change only the pattern. Then you're comparing patterns, not amounts.",
         shots=[split(GRID, 6.2, "Change\none thing", ["Keep the percent the same", "Change only the pattern"], kicker="Try it", focus=(0.5, 0.35)),
                split(LIGHTNING, 6.2, "Change\none thing", ["Keep the percent the same", "Change only the pattern", "Compare patterns, not amounts"],
                      kicker="Try it", focus=(0.5, 0.35), fact_at=[0.0, 0.0, 1.5])]),

    # 4 ------------------------------------------------------------------------------------------
    dict(chapter="4. Ironing",
         say="Setting four: ironing. The nozzle goes back over the top layer to smooth it. We printed four tiles on one "
             "plate, each with a different ironing setting. One hour 28 minutes.",
         shots=[split(TILES, 7.0, "Ironing", ["The nozzle goes back over the top layer", "It smooths the top"], kicker="Setting 4", start=0.3),
                split(TILES_PHOTO, 9.0, "Four\ntiles", ["Four ironing settings", "One plate", "1 h 28 min in our slice"], kicker="Our test")]),
    dict(say="On our print, the slicer's stock ironing values looked best to us. That's one printer and one matte "
             "filament, so run the coupon on yours. Our own rule: iron the flat faces people will see. The file is free "
             "on MakerWorld.",
         shots=[full(TILES_TL, 1.25, what="the ironing coupon printing"),
                split(TILES_PHOTO, 7.6, "Stock\nvalues", ["The slicer's stock ironing looked best to us", "One printer, one matte PLA"],
                      kicker="On our print", focus=(0.22, 0.3), zoom=1.7),
                split(TILES_PHOTO, 6.6, "Our rule", ["Iron the flat faces people will see"], kicker="What we do", focus=(0.75, 0.68), zoom=1.5),
                split(TILES_PHOTO, 6.6, "Free\nfile", ["Ironing Test Coupon", "On MakerWorld, by P3DT"], kicker="Try it", focus=(0.5, 0.55), zoom=1.15)]),

    # 5 ------------------------------------------------------------------------------------------
    dict(chapter="5. Fuzzy skin",
         say="Setting five: fuzzy skin. It roughens the outside wall on purpose. The number is thickness, in millimeters. "
             "Four cups: off, 0.06, 0.12 and 0.18.",
         shots=[split(CUPS, 6.0, "Fuzzy\nskin", ["Roughens the outside wall on purpose"], kicker="Setting 5", start=1.2),
                split(CUPS_PHOTO, 7.4, "Four\ncups", ["Off, 0.06, 0.12 and 0.18", "The number is thickness, in mm"], kicker="Our test",
                      focus=(0.5, 0.72), zoom=1.5)]),
    dict(say="It only touches the outer wall, so the inside of each cup stays smooth. At 0.18, the nozzle made about five "
             "times as many moves, and drew 48 percent more path, in the band we measured.",
         shots=[full(CUPS_TL, 8.7, "Outer wall only. The inside stays smooth.", what="the four cups printing"),
                bars(13.0, "Fuzzy skin at 0.18 mm", "Counted in a 1 mm band of our sliced file.",
                     [("Moves, off", "890", 0.19, ""), ("Moves, 0.18", "4,676", 1.0, "about 5 times as many"),
                      ("Path, off", "2,624 mm", 0.674, ""), ("Path, 0.18", "3,895 mm", 1.0, "48% more")],
                     "The four-cup plate slices at 2 h 53 min.", gold=1, step=2.2)]),
    dict(say="We liked 0.12 and 0.18. To try it, print the same cup with fuzzy skin off, then at two or three "
             "thicknesses, and feel them. A photo won't tell you much. This sampler is free on MakerWorld too.",
         shots=[split(CUPS, 4.4, "0.12\nor 0.18", ["We liked both"], kicker="Our pick", start=7.2),
                split(CUPS_PHOTO, 7.4, "Feel it", ["Print one cup with it off", "Then two or three thicknesses", "Judge it by touch"],
                      kicker="Try it", focus=(0.5, 0.75), zoom=1.8),
                split(CUPS_PHOTO, 6.6, "Free\nfile", ["Fuzzy Skin Sampler", "On MakerWorld, by P3DT"], kicker="Try it", focus=(0.5, 0.62), zoom=1.3)]),

    # bonus --------------------------------------------------------------------------------------
    dict(chapter="Bonus: a bridging test",
         say="One bonus, and it's a test of the printer, not a setting. A bridge is plastic printed across a gap with "
             "nothing under it. Ours had six gaps, from 10 to 60 millimeters, supports off.",
         shots=[full(BRIDGE_BUILD, 5.8, "Bonus: a bridging test"),
                full(BRIDGE_TL, 3.5, "Plastic across a gap, nothing under it"),
                bars(8.6, "Six gaps, supports off", "Each bar is 5 mm wide and 3 mm thick, with a post at each end.",
                     [(g, "", (i + 1) / 6, "") for i, g in enumerate(GAPS)], "The face to judge is the underside of each bar.", step=0.9, first=0.6)]),
    dict(say="The 10 millimeter bridge came out clean. The longer ones had slight stringing underneath. Now we know where "
             "our printer needs help, and so will you.",
         shots=[full(BRIDGE_DONE, 2.7, "Ours: clean at 10 mm only"),
                bars(10.6, "Our result", "Scott's own words on the print: good for the smallest one.",
                     [(g, "clean" if i == 0 else "slight stringing underneath", (i + 1) / 6, "") for i, g in enumerate(GAPS)],
                     "One print, one printer, one filament.", gold=0, step=1.0, first=0.6, span=0.62)]),

    # close --------------------------------------------------------------------------------------
    dict(chapter="Recap",
         say="So: layer height, infill percent, infill pattern, ironing and fuzzy skin. Change one thing at a time, keep "
             "the test prints, and write the setting on them.",
         shots=[dict(kind="tiles", dur=13.8, title="Five settings, one at a time", label="REAL", step=1.9, what="the five tests",
                     tiles=[(STAND_TL + "@4.0", "Layer height", (0.62, 0.5)), (ALL_BOXES, "Infill percent", (0.5, 0.5)),
                            (BOTH, "Infill pattern", (0.5, 0.5)), (TILES_PHOTO, "Ironing", (0.5, 0.5)), (CUPS_PHOTO, "Fuzzy skin", (0.5, 0.6))])]),
    dict(say="The two free test files are on MakerWorld, under P3DT. Our print files are at payhip dot com slash "
             "OnBrandCraftz. Which setting should we test next?",
         shots=[split(CUPS_PHOTO, 8.0, "Free\ntest files", ["Ironing coupon and fuzzy skin sampler: MakerWorld, P3DT",
                                                            "Our print files: payhip.com/OnBrandCraftz"], kicker="Where to get them"),
                dict(kind="triptych", dur=6.0, srcs=[(BOXES, 0.4), (CUPS, 4.0), (TILES, 0.3)], label="REAL",
                     text="Which setting should\nwe test next?", text_at=0.6, what="our test prints coming off the plate")]),
]

# The thumbnail (thumbnail.py): our own photo of the infill sampler, cropped and resized only.
THUMB = dict(photo=BOXES_TOP, focus=(0.55, 0.42), zoom=1.55, big="5", beside=["SETTINGS", "TO TEST"],
             below=["ON A NEW", "3D PRINTER"])
