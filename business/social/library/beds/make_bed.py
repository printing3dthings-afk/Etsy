#!/usr/bin/env python3
"""A plain music bed made from scratch (no samples, no loops from anyone else), so it carries no licence
question: written for OnBrandCraftz on 2026-12-13. Soft music-box plucks over a quiet pad, C major,
I-vi-IV-V at 96 bpm, written to loop cleanly.   python3 make_bed.py out.wav [seconds]"""
import sys, wave
import numpy as np
SR = 48000
out = sys.argv[1]; secs = float(sys.argv[2]) if len(sys.argv) > 2 else 20.0
bpm = 96; beat = 60 / bpm; bar = 4 * beat
n = int(SR * secs)
L = np.zeros(n); R = np.zeros(n)
def hz(m): return 440 * 2 ** ((m - 69) / 12)
chords = [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62]]   # C, Am, F, G
arp = [0, 1, 2, 1, 2, 1, 0, 2]          # eighth-note pattern over the chord, an octave up
def pluck(t0, m, amp, pan):
    i0 = int(t0 * SR); d = int(1.6 * SR)
    if i0 >= n: return
    t = np.arange(min(d, n - i0)) / SR
    f = hz(m)
    env = np.exp(-t * 3.2) * (1 - np.exp(-t * 900))
    s = (np.sin(2*np.pi*f*t) + 0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*6) + 0.12*np.sin(2*np.pi*3.01*f*t)*np.exp(-t*9)) * env * amp
    L[i0:i0+len(t)] += s * (1 - pan); R[i0:i0+len(t)] += s * pan
def pad(t0, notes, dur, amp):
    i0 = int(t0 * SR); m = min(int(dur * SR), n - i0)
    if m <= 0: return
    t = np.arange(m) / SR
    env = np.minimum(1, t / 0.6) * np.minimum(1, (dur - t) / 0.6)
    s = sum(np.sin(2*np.pi*hz(k - 12)*t + 0.3*np.sin(2*np.pi*0.2*t)) for k in notes) * env * amp
    L[i0:i0+m] += s; R[i0:i0+m] += s
t = 0.0; c = 0
while t < secs:
    ch = chords[c % 4]
    pad(t, ch, bar + 0.3, 0.05)
    pluck(t, ch[0] - 12, 0.22, 0.5)                   # bass note on the downbeat
    for k, a in enumerate(arp):
        pluck(t + k * beat / 2, ch[a] + 12, 0.16 if k % 2 == 0 else 0.11, 0.3 + 0.4 * (k % 2))
    t += bar; c += 1
def verb(x):
    y = x.copy()
    for d, g in ((0.031, .35), (0.047, .3), (0.071, .25), (0.113, .2), (0.157, .15)):
        k = int(d * SR); y[k:] += g * x[:-k]
    return y
L, R = verb(L), verb(R)
fade = int(0.8 * SR); ramp = np.linspace(1, 0, fade)
L[-fade:] *= ramp; R[-fade:] *= ramp
peak = max(abs(L).max(), abs(R).max()); L /= peak / 0.5; R /= peak / 0.5
pcm = (np.stack([L, R], 1) * 32767).astype('<i2')
with wave.open(out, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('wrote', out, secs, 's')
