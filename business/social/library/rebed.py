#!/usr/bin/env python3
"""Replace a finished cut's sound with the music bed alone (2026-12-15).

For a cut whose spec isn't in the library (quiz_infill_sparsest) and whose own sound
failed QA for a voice in the room. The picture stream is copied bit for bit, so nothing
on screen changes; the sound is the bed only, brought to -16 LUFS the way make_cut does.

    python3 rebed.py IN.mp4 OUT.mp4 [BED.wav]
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from make_cut import HERE, loudness

BED = HERE / "beds" / "obc_bed_musicbox_c_96bpm.wav"


def main():
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    bed = Path(sys.argv[3]) if len(sys.argv) > 3 else BED
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration",
                                "-of", "csv=p=0", str(src)], capture_output=True, text=True).stdout.strip())
    with tempfile.TemporaryDirectory() as td:
        mix, done = f"{td}/mix.wav", f"{td}/done.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-stream_loop", "-1", "-i", str(bed), "-t", f"{dur:.3f}",
                        "-af", "volume=0.25", "-ar", "48000", "-ac", "2", mix], check=True)
        lufs, _ = loudness(mix)
        gain = -16.0 - lufs
        for _ in range(4):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mix, "-af",
                            f"volume={gain:.2f}dB,alimiter=limit=0.56:attack=3:release=60:level=false", done], check=True)
            got, _ = loudness(done)
            if abs(-16.0 - got) <= 0.6:
                break
            gain += -16.0 - got
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-i", done, "-map", "0:v", "-c:v", "copy",
                        "-map", "1:a", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                        "-movflags", "+faststart", str(out)], check=True)
    l, p = loudness(out)
    print(f"wrote {out}: {dur:.1f} s, {l} LUFS, true peak {p} dB, picture stream copied")


if __name__ == "__main__":
    main()
