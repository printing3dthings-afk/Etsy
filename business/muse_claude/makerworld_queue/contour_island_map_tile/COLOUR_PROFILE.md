# Contour Island: 5-colour profile (Dec 15)

Scott's rule: the file and profile must show the colours the renders show. The renders show 5 colours by height; the current profiles are one colour. Keep the model **Private**.

Benson, on model 3823057:
1. In Bambu Studio, load `contour_island.stl` and set 5 filaments: 1 blue (sea), 2 sand (shore, frame top, compass), 3 green (forest), 4 gray (rock), 5 white (snow).
2. In the layer slider, add a filament change at **3.0 mm → 2 sand**, **5.0 mm → 3 green**, **9.0 mm → 4 gray**, **12.0 mm → 5 white**.
3. Check the preview shows sea, shore, forest, rock and snow in those colours, matching the renders.
4. Upload it as a profile named `5 Colors by Height - Blue / Sand / Green / Gray / White`. Keep the one-colour profiles.

**Open for Scott:** the P1S has one AMS with 4 slots, so printing the 5th colour (white snow) on it needs one spool change by hand during the print, or dropping to 4 colours. I haven't checked how Bambu Studio maps a 5th filament on a single AMS, and this is not proven on a real print. The profile above is so the MakerWorld preview matches the renders.
