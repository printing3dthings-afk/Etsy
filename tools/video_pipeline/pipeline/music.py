"""Original music-box arrangements of public-domain carols, synthesized here.

Nothing is sampled or downloaded: the tones are generated from math, and the
melodies are traditional/public-domain compositions (pre-1900). License note
is written next to each video (MUSIC_LICENSE.txt).
"""
import math, wave
import numpy as np

SR = 44100
NOTE = {n: i for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def hz(name):
    n, o = name[:-1], int(name[-1])
    return 440.0 * 2 ** ((NOTE[n] + 12 * (o + 1) - 69) / 12)


# (note, beats). "R" = rest. Chords: (root triad notes, beats)
SONGS = {
    "jingle_bells": dict(
        title="Jingle Bells (James Lord Pierpont, 1857)", bpm=118,
        mel=[("E5", 1), ("E5", 1), ("E5", 2), ("E5", 1), ("E5", 1), ("E5", 2), ("E5", 1), ("G5", 1), ("C5", 1.5), ("D5", .5), ("E5", 4),
             ("F5", 1), ("F5", 1), ("F5", 1.5), ("F5", .5), ("F5", 1), ("E5", 1), ("E5", 1), ("E5", .5), ("E5", .5),
             ("E5", 1), ("D5", 1), ("D5", 1), ("E5", 1), ("D5", 2), ("G5", 2)],
        ch=[("C", 8), ("C", 4), ("C", 4), ("F", 4), ("C", 4), ("D", 4), ("G", 4)]),
    "deck_the_halls": dict(
        title="Deck the Halls (traditional Welsh melody)", bpm=112,
        mel=[("G5", 1.5), ("F5", .5), ("E5", 1), ("D5", 1), ("C5", 1), ("D5", 1), ("E5", 1), ("C5", 1),
             ("D5", .5), ("E5", .5), ("F5", .5), ("D5", .5), ("E5", 1.5), ("D5", .5), ("C5", 1), ("B4", 1), ("C5", 2), ("R", 2)],
        ch=[("C", 4), ("C", 2), ("G", 2), ("G", 2), ("C", 2), ("F", 1), ("G", 1), ("C", 4)]),
    "silent_night": dict(
        title="Silent Night (Franz Xaver Gruber, 1818)", bpm=96,
        mel=[("G5", 1.5), ("A5", .5), ("G5", 1), ("E5", 3), ("G5", 1.5), ("A5", .5), ("G5", 1), ("E5", 3),
             ("D6", 2), ("D6", 1), ("B5", 3), ("C6", 2), ("C6", 1), ("G5", 3)],
        ch=[("C", 6), ("C", 6), ("G", 6), ("C", 6)]),
}
TRIADS = {"C": ["C3", "E3", "G3"], "F": ["F2", "A2", "C3"], "G": ["G2", "B2", "D3"], "D": ["D3", "F#3", "A3"], "Am": ["A2", "C3", "E3"]}


def tone(f, dur, amp, kind="box"):
    n = int(SR * dur); t = np.arange(n) / SR
    if kind == "box":  # music box / celesta: bright partials, fast decay
        env = np.exp(-t * 3.2) * (1 - np.exp(-t * 400))
        s = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t * 6)
             + 0.18 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t * 9) + 0.08 * np.sin(2 * np.pi * f * 4.2 * t) * np.exp(-t * 14))
    elif kind == "pad":
        env = np.minimum(1, t / 0.5) * np.minimum(1, (dur - t) / 0.6).clip(0)
        s = sum(np.sin(2 * np.pi * f * d * t + p) for d, p in ((1, 0), (1.003, 1), (0.997, 2))) / 3 + 0.2 * np.sin(2 * np.pi * f * 2 * t)
    else:  # soft bass pluck
        env = np.exp(-t * 2.2) * (1 - np.exp(-t * 200))
        s = np.sin(2 * np.pi * f * t) + 0.2 * np.sin(2 * np.pi * f * 2 * t)
    return amp * env * s


def reverb(x, mix=0.28):
    out = x.copy()
    for d, g in ((0.031, .5), (0.047, .45), (0.071, .4), (0.113, .33), (0.163, .27), (0.229, .2), (0.31, .14)):
        k = int(d * SR)
        y = np.zeros_like(x); y[k:] = x[:-k] * g
        out += y * mix * 1.6
    return out


def render(song, seconds, path, hits=(), seed=1):
    sg = SONGS[song]; beat = 60 / sg["bpm"]
    n = int(SR * (seconds + 1)); L = np.zeros(n); Rr = np.zeros(n)
    # loop the phrase until the clip ends
    t = 0.4
    while t < seconds:
        tt = t
        for note, b in sg["mel"]:
            if note != "R" and tt < seconds:
                s = tone(hz(note), min(3.0, b * beat + 1.5), 0.20)
                i = int(tt * SR); e = min(n, i + len(s)); L[i:e] += s[:e - i] * 0.9; Rr[i:e] += s[:e - i]
            tt += b * beat
        tc = t
        for chd, b in sg["ch"]:
            if tc < seconds:
                for k, nn in enumerate(TRIADS[chd]):
                    s = tone(hz(nn) * 2, b * beat, 0.045, "pad")
                    i = int(tc * SR); e = min(n, i + len(s)); L[i:e] += s[:e - i] * (1.1 if k == 0 else 0.8); Rr[i:e] += s[:e - i] * (0.8 if k == 0 else 1.1)
                s = tone(hz(TRIADS[chd][0]), b * beat, 0.11, "bass")
                i = int(tc * SR); e = min(n, i + len(s)); L[i:e] += s[:e - i]; Rr[i:e] += s[:e - i]
            tc += b * beat
        t = max(tt, tc)
    # sleigh-bell shimmer: filtered noise ticks on the beat
    rng = np.random.default_rng(seed)
    bt = 0.4
    while bt < seconds:
        k = int(0.09 * SR); env = np.exp(-np.arange(k) / SR * 45)
        nz = rng.normal(0, 1, k); nz = np.diff(np.r_[0, nz]) * env * 0.035
        i = int(bt * SR); e = min(n, i + k); L[i:e] += nz[:e - i]; Rr[i:e] += nz[:e - i] * 0.8
        bt += beat
    # sound design hits: ("click", t) LED switch, ("whoosh", t) scene change
    for kind, ht in hits:
        i = int(ht * SR)
        if kind == "click":
            k = int(0.03 * SR); s = rng.normal(0, 1, k) * np.exp(-np.arange(k) / SR * 300) * 0.35
            s += np.sin(2 * np.pi * 2400 * np.arange(k) / SR) * np.exp(-np.arange(k) / SR * 200) * 0.2
        elif kind == "chime":
            s = sum(tone(hz(nn), 2.5, 0.12) for nn in ("C6", "E6", "G6"))
        else:
            k = int(0.5 * SR); tt_ = np.arange(k) / SR
            nz = rng.normal(0, 1, k); nz = np.convolve(nz, np.ones(30) / 30, "same")
            s = nz * np.sin(np.pi * tt_ / 0.5) ** 2 * 0.25
        e = min(n, i + len(s)); L[i:e] += s[:e - i]; Rr[i:e] += s[:e - i]
    L, Rr = reverb(L), reverb(Rr)
    st = np.stack([L, Rr], 1)[: int(SR * seconds)]
    fade = int(SR * 1.2); st[-fade:] *= np.linspace(1, 0, fade)[:, None]; st[:int(SR*0.05)] *= np.linspace(0, 1, int(SR*0.05))[:, None]
    st = st / (np.abs(st).max() + 1e-9) * 0.8
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype("<i2").tobytes())
    return sg["title"]
