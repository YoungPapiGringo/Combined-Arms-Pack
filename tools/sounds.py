"""Every sound of the pack, made from nothing but arithmetic: noise, decaying tones and echoes. No recordings.

python3 tools/sounds.py            writes pack/assets/combinedarms/sounds/ and sounds.json

Kinds of sounds:
- shots and explosions: a pressure wave, as sharp as the gun is small, its echo off the ground and the land around, and a low
  thump for the big ones. Those that carry far have a second version, `_far`: only the low part gets there.
- engines: pieces of 1.75 seconds that fade in and out at their ends. The plugin plays the next one a quarter of a second before the
  last one is over, a little higher or lower as the engine turns faster or slower, so they run on without a seam. They are quiet, and
  nothing in them whistles.
- what belongs to them: tracks, water along a hull, a horn, a hull that breaks up.
"""
import json
import os
import subprocess
import sys

import numpy as np
from scipy import signal

RATE = 44100
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'pack', 'assets', 'combinedarms')
LOOP, FADE = 1.75, 0.25                              # an engine's piece, and how long it fades at each end


def rng(name, n=0):
    return np.random.default_rng(abs(hash_of(f'{name}/{n}')))


def hash_of(text):
    h = 2166136261
    for c in text.encode():
        h = (h ^ c) * 16777619 & 0xffffffff
    return h


def t(seconds):
    return np.arange(int(seconds * RATE)) / RATE


def band(x, low=None, high=None, order=2):
    """Keeps what is between two pitches."""
    if low and high:
        sos = signal.butter(order, [low, high], 'bandpass', fs=RATE, output='sos')
    elif low:
        sos = signal.butter(order, low, 'highpass', fs=RATE, output='sos')
    else:
        sos = signal.butter(order, high, 'lowpass', fs=RATE, output='sos')
    return signal.sosfilt(sos, x)


def white(r, seconds):
    return r.standard_normal(int(seconds * RATE))


def brown(r, seconds, low=18):
    x = signal.lfilter([1], [1, -0.998], white(r, seconds))
    x = band(x, low=low)
    return x / np.abs(x).max()


def pink(r, seconds):
    n = int(seconds * RATE)
    f = np.fft.rfftfreq(n, 1 / RATE)
    spec = np.fft.rfft(r.standard_normal(n)) / np.sqrt(np.maximum(f, 15))
    x = np.fft.irfft(spec, n)
    return x / x.std()


def add(into, what, at=0.0, gain=1.0):
    i = int(at * RATE)
    n = min(len(what), len(into) - i)
    if n > 0:
        into[i:i + n] += what[:n] * gain
    return into


def wave(seconds, sharp, total=0.25):
    """The pressure wave of a shot: up at once, down below nothing, and back. `sharp`: how long the push lasts."""
    x = t(total)
    return (1 - x / sharp) * np.exp(-1.1 * x / sharp)


def echo(r, x, seconds, bright, wet, first=0.012):
    """What the ground and the land around give back: dense, and duller the later it comes."""
    n = int(seconds * RATE)
    k = np.arange(n) / RATE
    tail = r.standard_normal(n) * np.exp(-k / (seconds * 0.22))
    pieces, out = 6, np.zeros(n)
    for i in range(pieces):                                       # each part of the tail has lost more of its top than the one before
        a, b = i * n // pieces, (i + 1) * n // pieces
        w = np.zeros(n)
        edge = int(0.03 * RATE)
        w[max(0, a - edge):min(n, b + edge)] = 1
        w = np.convolve(w, np.ones(edge) / edge, 'same')
        out += band(tail, high=max(120, bright * 0.55 ** i)) * w * 1.25 ** i
    out /= np.sqrt((out ** 2).sum()) + 1e-9
    wetted = signal.fftconvolve(np.concatenate([x, np.zeros(n)]), out)[:len(x) + n]
    dry = np.concatenate([x, np.zeros(n)])
    ground = np.zeros_like(dry)
    add(ground, band(x, high=bright * 0.8), first, 0.5)
    level = np.sqrt((dry ** 2).sum())
    return dry + ground + wetted * wet * level / (np.sqrt((wetted ** 2).sum()) + 1e-9)


def sweep(f0, f1, seconds, decay):
    """A tone that falls from one pitch to another while it dies away: the thump."""
    x = t(seconds)
    f = f1 + (f0 - f1) * np.exp(-x * 5 / seconds)
    return np.sin(2 * np.pi * np.cumsum(f) / RATE) * np.exp(-x / decay)


def ring(r, pitches, decay, seconds, shimmer=0.0):
    """Struck metal: tones that don't fit together, the high ones gone first."""
    x = t(seconds)
    out = np.zeros_like(x)
    for i, f in enumerate(pitches):
        out += np.sin(2 * np.pi * f * (1 + shimmer * r.uniform(-1, 1)) * x + r.uniform(0, 6)) * np.exp(-x / (decay * pitches[0] / f) ) * r.uniform(0.5, 1) / (1 + i * 0.35)
    return out / (np.abs(out).max() + 1e-9)


def a_weight(f):
    """How much of each pitch the ear hears, as a factor."""
    f2 = np.maximum(f, 1.0) ** 2
    w = 12194 ** 2 * f2 ** 2 / ((f2 + 20.6 ** 2) * np.sqrt((f2 + 107.7 ** 2) * (f2 + 737.9 ** 2)) * (f2 + 12194 ** 2))
    return w * 1.2589


def heard(x):
    """How loud it is to the ear on average, in dB."""
    spec = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / RATE)
    return 10 * np.log10((np.abs(spec * a_weight(f)) ** 2).sum() * 2 / len(x) ** 2 + 1e-15)


OCTAVES = np.array([31.5, 63, 125, 250, 500, 1000, 2000, 4000, 8000])
# How much of a sound is in each of those, in dB: what real ones have. The low end is kept in check, so small speakers can play them.
TONES = {
    'light': (-30, -14, -5, -1, 0, -2, -4, -8, -15),
    'auto': (-22, -6, -1, 0, -2, -5, -8, -13, -20),
    'gun': (-13, -2, 0, -1, -4, -7, -11, -17, -25),
    'heavy': (-7, 0, 0, -2, -6, -10, -15, -22, -31),
    'far': (-9, 0, 0, -4, -12, -22, -34, -46, -60),
    'tube': (-20, -5, 0, -1, -5, -11, -17, -24, -33),
    'rocket': (-20, -8, -2, 0, -1, -4, -7, -12, -18),
    'water': (-14, -3, -2, -3, -3, -3, -4, -8, -15),
    'metal': (-30, -16, -7, -3, 0, -1, -4, -9, -18),
    'diesel': (-12, -1, 0, -3, -7, -13, -20, -30, -42),
    'boiler': (-10, 0, 0, -4, -9, -15, -22, -32, -44),
    'turbine': (-18, -8, -3, 0, -4, -11, -18, -28, -40),
    'reactor': (-14, 0, 1, -5, -12, -22, -32, -44, -56),
    'piston': (-16, -4, 0, -1, -5, -11, -18, -28, -40),
    'jet': (-14, -6, -1, 0, -3, -8, -14, -22, -32),
    'rotor': (-14, -3, 0, -1, -5, -11, -17, -26, -36),
    'tracks': (-20, -9, -4, -2, 0, -4, -9, -17, -28),
    'wash': (-24, -12, -6, -2, 0, -2, -6, -13, -24),
}


def toned(x, tone, most=14):
    """Brings a sound closer to how such sounds are spread over high and low, by at most this many dB."""
    want = np.array(TONES[tone], float)
    rest = int(0.25 * RATE)                                        # room at both ends, or the end would come round to the start
    x = np.concatenate([np.zeros(rest), x, np.zeros(rest)])
    f = np.fft.rfftfreq(len(x), 1 / RATE)
    for _ in range(3):
        spec = np.fft.rfft(x)
        power = np.abs(spec) ** 2
        have = np.array([10 * np.log10(power[(f >= c / 2 ** 0.5) & (f < c * 2 ** 0.5)].sum() + 1e-12) for c in OCTAVES])
        off = want - have
        off -= np.average(off, weights=10 ** (want / 10))
        gain = np.interp(np.log2(np.maximum(f, 10)), np.log2(OCTAVES), np.clip(off, -most, most))
        x = np.fft.irfft(spec * 10 ** (gain / 20), len(x))
        most *= 0.5
    return x[rest:-rest]


def squash(x, drive):
    return np.tanh(x / (np.abs(x).max() + 1e-9) * drive) / np.tanh(drive)


def done(x, peak=0.89, fade_out=0.08, fade_in=0.0005):
    """Trims the quiet end, fades it out, and sets how loud it is."""
    x = x - x.mean()
    loud = np.abs(x).max()
    over = np.nonzero(np.abs(x) > loud * 0.004)[0]
    x = x[:min(len(x), over[-1] + int(0.05 * RATE))].copy()
    n = min(len(x) // 2, int(fade_out * RATE))
    x[-n:] *= np.cos(np.linspace(0, np.pi / 2, n)) ** 2
    n = int(fade_in * RATE)
    if n:
        x[:n] *= np.linspace(0, 1, n)
    return x / np.abs(x).max() * peak


def looped(x, tone, loud, most=0.7):
    """An engine's piece: as loud to the ear as asked, fading so two that overlap by a quarter of a second add up to one."""
    n = int(FADE * RATE)
    x = x[:int(LOOP * RATE)].copy()
    x = toned(x - x.mean(), tone)
    x *= 10 ** ((loud - heard(x)) / 20)
    x = np.tanh(x / most) * most
    up = np.sin(np.linspace(0, np.pi / 2, n))
    x[:n] *= up
    x[-n:] *= up[::-1]
    return x


# ------------------------------------------------------------------ guns

def machine_gun(n):
    r = rng('mg', n)
    x = np.zeros(int(0.3 * RATE))
    add(x, wave(0, 0.0011 * r.uniform(0.9, 1.15), 0.05))
    add(x, band(white(r, 0.06), 700, 6500) * np.exp(-t(0.06) / 0.010), 0, 0.30)
    add(x, sweep(190, 75, 0.14, 0.035), 0, 0.55)
    add(x, ring(r, [1900, 2730, 4100, 5600], 0.018, 0.08, 0.03), 0.028, 0.07)
    return done(squash(toned(echo(r, x, 0.5, 4200, 0.6), 'light'), 2.2), 0.85)


def autocannon(n, heavy=False):
    r = rng('auto' + 'heavy' * heavy, n)
    k = 1.55 if heavy else 1.0
    x = np.zeros(int(0.45 * k * RATE))
    add(x, wave(0, 0.0021 * k * r.uniform(0.92, 1.1), 0.08))
    add(x, band(white(r, 0.1), 350, 4200 / k) * np.exp(-t(0.1) / (0.018 * k)), 0, 0.34)
    add(x, sweep(150 / k, 62, 0.25, 0.05 * k), 0, 0.5)
    add(x, ring(r, [820, 1310, 2050, 3300], 0.03, 0.12, 0.03), 0.045 * k, 0.07)
    return done(squash(toned(echo(r, x, 0.9 * k, 3400 / k, 0.75), 'auto'), 2.4), 0.9)


def gatling(n, rate, low, seconds=0.40):
    """A burst of one of those with many barrels: no single shots any more, a tearing roar."""
    r = rng(f'gatling{rate}', n)
    x = np.zeros(int((seconds + 0.1) * RATE))
    at = 0.0
    while at < seconds:
        add(x, wave(0, 0.0012 * r.uniform(0.85, 1.2), 0.03), at, r.uniform(0.75, 1))
        at += r.normal(1, 0.06) / rate
    x += band(white(r, seconds + 0.1), 250, 3200) * 0.07
    x = echo(r, x, 0.35, 2600, 0.7)[:int((seconds + 0.1) * RATE)]
    x = toned(band(x, low=low), 'light' if low > 100 else 'auto', 9)
    f = int(0.1 * RATE)
    x[:int(0.03 * RATE)] *= np.linspace(0, 1, int(0.03 * RATE))
    x[-f:] *= np.cos(np.linspace(0, np.pi / 2, f))
    x = x[:int((seconds + 0.1) * RATE)]
    return squash(x, 1.6) * 0.62


def cannon(name, n, size, tone, drive=2.6, peak=0.88):
    """Guns from 57 mm (size 1) to a battleship's (size 4)."""
    r = rng(name, n)
    long = 0.8 + 0.75 * size
    x = np.zeros(int(long * RATE))
    push = 0.0034 * size ** 0.95
    add(x, wave(0, push * r.uniform(0.95, 1.08), 0.3))
    add(x, band(white(r, 0.35), 160 / size ** 0.5, 3600 / size ** 0.6) * np.exp(-t(0.35) / (0.03 * size ** 0.7)), 0, 0.42)
    add(x, band(white(r, long), 140 / size ** 0.4, 1500 / size ** 0.45) * np.exp(-t(long) / (0.07 + 0.05 * size)), 0.002, 0.5)
    add(x, sweep(120 / size ** 0.4, 36 + 14 / size, 0.55 + 0.35 * size, 0.09 + 0.07 * size), 0.001, 0.6)
    add(x, brown(r, long) * np.exp(-t(long) / (0.14 + 0.18 * size)), 0.01, 0.35 + 0.1 * size)
    return done(squash(toned(echo(r, x, 1.2 + 0.8 * size, 3600 / size ** 0.45, 0.5 + 0.12 * size, 0.014), tone), drive), peak, 0.3)


def far(name, n, size):
    """The same from far away: a soft thud, and the land rolling it on."""
    r = rng(name + 'far', n)
    long = 1.3 + 0.7 * size
    x = np.zeros(int(long * RATE))
    add(x, band(wave(0, 0.02 * size ** 0.5, 0.4), high=260 / size ** 0.3))
    add(x, brown(r, long) * np.exp(-((t(long) - 0.12) / (0.28 + 0.13 * size)) ** 2), 0, 0.8)
    for _ in range(int(3 + 2 * size)):
        add(x, brown(r, 0.5) * np.hanning(int(0.5 * RATE)), r.uniform(0.15, long - 0.7), r.uniform(0.1, 0.4))
    x = band(x, 26, 420 / size ** 0.35)
    return done(squash(toned(echo(r, x, 1.4 + 0.5 * size, 420, 0.8), 'far'), 1.6), 0.8, 0.5, 0.004)


def railgun(n):
    r = rng('rail', n)
    x = np.zeros(int(1.6 * RATE))
    k = t(0.16)
    f = 180 + 3200 * np.exp(-k / 0.035)
    add(x, signal.sawtooth(2 * np.pi * np.cumsum(f) / RATE) * np.exp(-k / 0.05), 0, 0.4)
    add(x, wave(0, 0.0016, 0.1), 0.006, 1.2)
    add(x, band(white(r, 0.4), 900, 8000) * np.exp(-t(0.4) / 0.05), 0.006, 0.4)
    add(x, sweep(110, 38, 0.8, 0.2), 0.008, 1.0)
    for _ in range(26):                                            # the rails, sparking
        add(x, band(white(r, 0.006), low=2500) * np.exp(-t(0.006) / 0.0015), 0.03 + r.exponential(0.11), r.uniform(0.05, 0.3))
    add(x, ring(r, [410, 655, 1130, 1720], 0.35, 1.2, 0.01), 0.01, 0.12)
    return done(squash(toned(echo(r, x, 1.8, 3600, 0.6), 'auto'), 2.2), 0.88, 0.3)


def mortar(n, small=False):
    """A tube: hollow, more of a cough than a bang."""
    r = rng('mortar' + 's' * small, n)
    f = 168 if small else 118
    x = np.zeros(int(0.9 * RATE))
    k = t(0.5)
    for i, g in ((1, 1.0), (3, 0.34), (5, 0.15), (7, 0.07)):
        add(x, np.sin(2 * np.pi * f * i * k * (1 - 0.06 * np.exp(-k / 0.03))) * np.exp(-k / (0.075 / i ** 0.5)), 0, g)
    add(x, wave(0, 0.004, 0.1), 0, 0.8)
    add(x, band(white(r, 0.3), 180, 1500) * np.exp(-t(0.3) / 0.05), 0.002, 0.25)
    add(x, sweep(95, 42, 0.4, 0.09), 0, 0.7)
    return done(squash(toned(echo(r, x, 1.1, 1500, 0.5), 'tube'), 1.7), 0.88, 0.2)


def grenade(n):
    r = rng('grenade', n)
    x = np.zeros(int(0.3 * RATE))
    k = t(0.14)
    add(x, np.sin(2 * np.pi * 260 * k) * np.exp(-k / 0.022), 0, 1)
    add(x, wave(0, 0.0022, 0.05), 0, 0.7)
    add(x, band(white(r, 0.1), 400, 2600) * np.exp(-t(0.1) / 0.02), 0, 0.2)
    return done(squash(toned(echo(r, x, 0.4, 2200, 0.4), 'auto', 8), 1.5), 0.8)


# ------------------------------------------------------------------ rockets, missiles, bombs and torpedoes

def launch(name, n, size):
    """A rocket motor lights, roars past and is gone."""
    r = rng(name, n)
    long = 1.1 + 1.0 * size
    k = t(long)
    roar = pink(r, long)
    gone = np.exp(-np.maximum(0, k - 0.12 * size) / (0.28 + 0.27 * size))
    rough = 1 + 0.45 * band(white(r, long), high=28) / 0.035 * 0.2
    near = band(roar, 90 / size ** 0.5, 5200) * np.exp(-k / (0.22 * size ** 0.5))
    later = band(roar, 60 / size ** 0.5, 900) * 1.25
    x = (near + later) * gone * rough * np.minimum(1, k / 0.012)
    crackle = np.zeros_like(k)
    for _ in range(int(60 * size)):
        add(crackle, wave(0, r.uniform(0.0008, 0.003), 0.02), r.exponential(0.25 * size), r.uniform(0.3, 1.1))
    x += band(crackle, high=3800) * gone * 1.5
    add(x, sweep(120, 40, 0.5, 0.12), 0, 2.6 * size ** 0.5)
    add(x, wave(0, 0.006 * size, 0.2), 0, 2.2)
    return done(squash(toned(echo(r, x, 0.9 + 0.6 * size, 2600, 0.45), 'rocket'), 1.9), 0.9, 0.35, 0.001)


def torpedo(n):
    r = rng('torpedo', n)
    x = np.zeros(int(1.8 * RATE))
    add(x, band(white(r, 0.6), 120, 1900) * np.exp(-t(0.6) / 0.11) * np.minimum(1, t(0.6) / 0.008), 0, 0.55)       # air
    add(x, sweep(85, 38, 0.5, 0.12), 0, 1.3)
    add(x, band(white(r, 0.9), 350, 4200) * np.exp(-((t(0.9) - 0.13) / 0.16) ** 2), 0.42, 0.45)                     # and into the water
    add(x, sweep(70, 34, 0.5, 0.11), 0.47, 0.9)
    bubbles(r, x, 0.55, 1.1, 24, 0.14)
    return done(squash(toned(x, 'water'), 1.5), 0.85, 0.3)


def bubbles(r, x, start, long, count, gain):
    for _ in range(count):
        d = r.uniform(0.02, 0.07)
        k = t(d)
        f = r.uniform(240, 900)
        add(x, np.sin(2 * np.pi * f * k * (1 + 2.2 * k / d * 0.3)) * np.sin(np.pi * k / d) ** 2, start + r.uniform(0, 1) ** 1.5 * long, gain * r.uniform(0.3, 1))


def bomb_release(n):
    r = rng('release', n)
    x = np.zeros(int(0.5 * RATE))
    add(x, ring(r, [310, 742, 1180, 1960, 2870], 0.05, 0.3, 0.02), 0, 0.7)
    add(x, band(white(r, 0.05), 500, 5000) * np.exp(-t(0.05) / 0.008), 0, 0.3)
    add(x, ring(r, [260, 590, 1420], 0.04, 0.2, 0.02), 0.07, 0.45)
    add(x, sweep(130, 60, 0.2, 0.05), 0.002, 0.7)
    return done(squash(toned(echo(r, x, 0.25, 2200, 0.2), 'metal', 9), 1.3), 0.7)


def incoming(n):
    """A shell on its way down: the whistle falls as it comes."""
    r = rng('incoming', n)
    long = 1.5
    k = t(long)
    f = (1250 + 60 * n) * (1 - 0.52 * (k / long) ** 1.7)
    tone = np.sin(2 * np.pi * np.cumsum(f * (1 + 0.006 * np.sin(2 * np.pi * 19 * k))) / RATE)
    air = white(r, long)
    out = np.zeros_like(k)
    for i in range(12):                                            # air that whistles at about the same pitch
        a, b = i * len(k) // 12, (i + 1) * len(k) // 12
        w = np.zeros_like(k)
        w[a:b] = 1
        w = np.convolve(w, np.ones(1200) / 1200, 'same')
        c = f[(a + b) // 2]
        out += band(air, c * 0.86, c * 1.16) * w
    out /= out.std()
    louder = (0.06 + (k / long) ** 2.4) * np.minimum(1, (long - k) / 0.03)
    return done((tone * 0.42 + out * 0.42 + band(air, 200, 900) * 0.25) * louder, 0.5, 0.03, 0.05)


# ------------------------------------------------------------------ what they do

def explosion(name, n, size):
    """From a grenade (0.6) to a magazine going up (3)."""
    r = rng(name, n)
    long = 1.0 + 1.1 * size
    k = t(long)
    x = np.zeros(len(k))
    add(x, wave(0, 0.009 * size ** 0.8, 0.5), 0, 1)
    add(x, band(white(r, 0.5), 90, 3000 / size ** 0.5) * np.exp(-t(0.5) / (0.045 * size ** 0.6)), 0, 0.5)
    add(x, band(white(r, long), 110 / size ** 0.4, 1300 / size ** 0.4) * np.exp(-k / (0.1 + 0.09 * size)), 0.003, 0.5)
    add(x, sweep(95 / size ** 0.3, 32, 0.7 + 0.6 * size, 0.13 + 0.12 * size), 0.002, 0.7)
    roll = 1 + 0.6 * np.sin(2 * np.pi * np.cumsum(3 + 2 * np.sin(k * 3.1 + n)) / RATE)
    add(x, brown(r, long) * np.exp(-k / (0.22 + 0.3 * size)) * roll, 0.02, 0.75)
    for _ in range(int(16 * size)):                                # what it threw up comes down
        d = r.uniform(0.01, 0.05)
        add(x, band(white(r, d), r.uniform(200, 700), r.uniform(1200, 3500)) * np.hanning(int(d * RATE)), 0.25 + r.exponential(0.3 * size), r.uniform(0.02, 0.14))
    return done(squash(toned(echo(r, x, 1.3 + 0.8 * size, 3200 / size ** 0.4, 0.95), 'gun' if size < 1.8 else 'heavy'), 2.6), 0.88, 0.4)


def splash(name, n, size):
    """A column of water goes up, and rains back down."""
    r = rng(name, n)
    long = 0.7 + 1.1 * size
    k = t(long)
    x = band(white(r, long), 260 / size ** 0.5, 5200) * (np.exp(-((k - 0.05 * size) / (0.07 * size)) ** 2) + 0.42 * np.exp(-((k - 0.45 * size) / (0.28 * size)) ** 2)) * 0.5
    add(x, sweep(120 / size ** 0.6, 34, 0.5, 0.1 * size), 0, 1.5 * size ** 0.4)
    bubbles(r, x, 0.1, long * 0.5, int(10 * size), 0.035)
    for _ in range(int(160 * size)):                               # drops
        add(x, band(white(r, 0.008), low=1500) * np.hanning(int(0.008 * RATE)), 0.2 * size + r.uniform(0, 1) ** 1.6 * long * 0.7, r.uniform(0.01, 0.06))
    return done(squash(toned(x, 'water'), 1.5), 0.85, 0.25, 0.002)


def under_water(n):
    """A depth charge or a torpedo goes off: dull, and then the sea comes up."""
    r = rng('under', n)
    x = np.zeros(int(3.0 * RATE))
    add(x, band(wave(0, 0.018, 0.5), high=480), 0, 1.4)
    add(x, sweep(70, 24, 1.3, 0.34), 0.002, 1.5)
    add(x, brown(r, 2.2) * np.exp(-t(2.2) / 0.5), 0.02, 0.8)
    add(x, splash('under', n + 10, 1.5), 0.3, 0.55)
    return done(squash(toned(x, 'heavy'), 2.0), 0.88, 0.4)


def metal(name, n, pitches, decay, thud, tone='metal'):
    r = rng(name, n)
    x = np.zeros(int(1.0 * RATE))
    k = r.uniform(0.93, 1.07)
    add(x, ring(r, [p * k for p in pitches], decay, 0.9, 0.01), 0, 0.8)
    add(x, band(white(r, 0.05), 800, 6000) * np.exp(-t(0.05) / 0.006), 0, 0.4)
    add(x, sweep(170, 70, 0.2, 0.04), 0, thud)
    return done(squash(toned(echo(r, x, 0.35, 2500, 0.2), tone, 9), 1.4), 0.7, 0.15)


def loaded(n):
    """A round slides home, and the breech closes."""
    r = rng('loaded', n)
    x = np.zeros(int(0.9 * RATE))
    add(x, band(white(r, 0.22), 500, 2600) * np.hanning(int(0.22 * RATE)), 0, 0.10)
    add(x, ring(r, [420, 905, 1610, 2540], 0.06, 0.3, 0.02), 0.2, 0.5)
    add(x, ring(r, [285, 640, 1130, 1985, 3100], 0.09, 0.45, 0.02), 0.36, 0.9)
    add(x, sweep(140, 62, 0.25, 0.05), 0.36, 0.9)
    return done(squash(toned(echo(r, x, 0.3, 2400, 0.22), 'metal', 9), 1.3), 0.62, 0.1)


def wreck(n):
    """Something heavy is torn off its mount."""
    r = rng('wreck', n)
    x = np.zeros(int(1.6 * RATE))
    for i in range(7):
        add(x, ring(r, [p * r.uniform(0.8, 1.3) for p in (180, 395, 870, 1490, 2300)], 0.16, 0.7, 0.02), 0.02 + abs(r.normal(0, 0.18)) * i / 2, r.uniform(0.3, 0.8))
    k = t(0.7)
    f = 170 + 90 * np.sin(2 * np.pi * 2.2 * k) + 40 * band(white(r, 0.7), high=20) * 20
    add(x, signal.sawtooth(2 * np.pi * np.cumsum(f) / RATE) * np.hanning(len(k)), 0.25, 0.2)      # tearing
    add(x, sweep(110, 45, 0.5, 0.12), 0, 1.2)
    return done(squash(toned(echo(r, x, 0.9, 2400, 0.45), 'auto'), 1.8), 0.82, 0.3)


def groan(n):
    """A hull that breaks up."""
    r = rng('groan', n)
    long = 3.6
    k = t(long)
    f0 = [62, 54, 71][n % 3]
    bend = 1 + 0.28 * np.sin(2 * np.pi * 0.31 * k + n) + 0.1 * np.sin(2 * np.pi * 1.1 * k)
    phase = 2 * np.pi * np.cumsum(f0 * bend) / RATE
    stick = np.zeros_like(k)
    for i in range(1, 9):                                          # steel on steel: it catches and lets go
        stick += np.sin(phase * i + 0.8 * np.sin(phase * 0.5)) / i ** 0.8
    shape = np.clip(0.25 + 0.75 * np.sin(2 * np.pi * 0.45 * k + n * 1.3) + 0.35 * band(white(r, long), high=5) * 18, 0, 1.2)
    x = band(stick, 90, 1100) * shape * np.sin(np.pi * k / long) ** 0.7
    x += brown(r, long) * np.sin(np.pi * k / long) * 0.8
    for _ in range(4):
        add(x, ring(r, [150, 333, 720, 1210], 0.2, 0.8, 0.03), r.uniform(0.2, 2.6), r.uniform(0.3, 0.8))
    bubbles(r, x, 0.3, 2.8, 40, 0.3)
    return done(squash(toned(echo(r, x, 1.2, 1000, 0.5), 'tube', 9), 1.4), 0.7, 0.5, 0.1)


# ------------------------------------------------------------------ beams, decoys, horns

def laser(n):
    r = rng('laser', n)
    k = t(0.5)
    x = sum(np.sin(2 * np.pi * f * k + r.uniform(0, 6)) * g for f, g in ((110, 1), (220, 0.5), (330, 0.28), (660, 0.10), (992, 0.05)))
    x *= 1 + 0.12 * np.sin(2 * np.pi * 31 * k)
    x += band(white(r, 0.5), 1500, 5000) * 0.03
    return bump(x, 0.4)


def bump(x, peak, edge=0.1):
    """A short piece of something that goes on for as long as the trigger is held."""
    n = int(edge * RATE)
    up = np.sin(np.linspace(0, np.pi / 2, n))
    x = x.copy()
    x[:n] *= up
    x[-n:] *= up[::-1]
    return x / np.abs(x).max() * peak


def jammer(n):
    r = rng('jammer', n)
    k = t(0.5)
    x = np.sin(2 * np.pi * 180 * k + 3 * np.sin(2 * np.pi * 23 * k)) + 0.35 * np.sin(2 * np.pi * 540 * k + 2 * np.sin(2 * np.pi * 46 * k))
    return bump(x + band(white(r, 0.5), 700, 2600) * 0.25, 0.35)


def hailer(n):
    k = t(0.7)
    f = 620 + 420 * np.sin(np.pi * k / 0.7) ** 2
    phase = 2 * np.pi * np.cumsum(f) / RATE
    return bump(squash(np.sin(phase) + 0.5 * np.sin(2 * phase) + 0.3 * np.sin(3 * phase), 1.5), 0.5, 0.06)


def decoy(n):
    r = rng('decoy', n)
    x = np.zeros(int(1.1 * RATE))
    add(x, wave(0, 0.0035, 0.1), 0, 1)
    add(x, sweep(150, 70, 0.2, 0.04), 0, 0.8)
    add(x, band(white(r, 1.0), 1200, 6500) * np.exp(-t(1.0) / 0.3) * np.minimum(1, t(1.0) / 0.05), 0.04, 0.10)
    return done(squash(toned(echo(r, x, 0.4, 2600, 0.35), 'rocket', 9), 1.5), 0.75, 0.2)


def horn(n):
    """A ship's horn: two low notes that don't quite agree."""
    r = rng('horn', n)
    long = 2.8
    k = t(long)
    x = np.zeros_like(k)
    for f, g in ((92.5, 1), (116.5, 0.85)):
        for i in range(1, 12):
            x += np.sin(2 * np.pi * f * i * k * (1 - 0.004 * np.exp(-k / 0.12)) + r.uniform(0, 6)) * g / i ** 1.05 * (1.5 if 2 <= i <= 5 else 1)
    x += band(white(r, long), 200, 1400) * 0.3
    x *= np.minimum(1, k / 0.16) * np.minimum(1, (long - k) / 0.35)
    return done(squash(echo(r, band(x, high=1500), 1.6, 800, 0.5), 1.4), 0.8, 0.6, 0.01)


# ------------------------------------------------------------------ engines

def slow(r, seconds, pitch, depth):
    """A level that wanders: nothing that runs is perfectly even."""
    x = band(r.standard_normal(int((seconds + 2) * RATE)), high=pitch)[2 * RATE:]
    return 1 + depth * x / x.std()


def pulses(r, rate, seconds, uneven=0.08, pattern=(1,), jitter=0.01):
    """An engine's firing, one little push after the other. Comes out even over the 1.5 seconds after which pieces repeat."""
    x = np.zeros(int(seconds * RATE))
    step = 1 / rate
    for i in range(int(seconds * rate) + 1):
        add(x, wave(0, step * 0.16, step * 1.6), max(0, i * step + r.normal(0, jitter) * step), pattern[i % len(pattern)] * (1 + r.normal(0, uneven)))
    return x


def boiler(n):
    """Steam: a deep, even breath, and pumps somewhere below."""
    r = rng('boiler', n)
    x = brown(r, LOOP, 28) * 1.0
    x = band(x, high=170) * slow(r, LOOP, 1.5, 0.12)
    k = t(LOOP)
    x += np.sin(2 * np.pi * 48 * k) * 0.10 + np.sin(2 * np.pi * 96 * k) * 0.05
    beat = (0.5 + 0.5 * np.cos(2 * np.pi * 2 * k)) ** 4                       # two strokes a second
    x += band(pink(r, LOOP), 260, 900) * 0.016 * (0.5 + 0.9 * beat)
    x += band(brown(r, LOOP), 40, 130) * beat * 0.5
    return looped(x, 'boiler', -37)


def diesel(n):
    """A big diesel: a steady knock with a soft clatter on top."""
    r = rng('diesel', n)
    p = pulses(r, 80 / 3, LOOP, 0.10, (1, 0.82, 0.93, 0.78, 1.0, 0.86, 0.9, 0.8), 0.02)
    low = sum(band(p, f * 0.86, f * 1.16, 1) * g for f, g in ((52, 1.0), (88, 0.75), (150, 0.4), (265, 0.16)))
    knock = np.abs(band(p, high=90)) * band(white(r, LOOP), 600, 1700)
    x = low / low.std() + knock / knock.std() * 0.11 + band(brown(r, LOOP), high=120) * 0.9
    return looped(band(x, 30, 2600), 'diesel', -34)


def turbine(n):
    """A gas turbine: a smooth rush of air, with a note in it that stays in the background."""
    r = rng('turbine', n)
    k = t(LOOP)
    x = band(pink(r, LOOP), 70, 520) * slow(r, LOOP, 2, 0.06)
    x = x / x.std()
    for f, g in ((232, 0.16), (464, 0.10), (696, 0.05), (928, 0.022)):
        x += np.sin(2 * np.pi * np.cumsum(f * slow(r, LOOP, 1.2, 0.0012)) / RATE + r.uniform(0, 6)) * g * 1.4
    x += band(pink(r, LOOP), 700, 1900) * 0.05
    return looped(x, 'turbine', -35)


def reactor(n):
    """A reactor makes next to no noise: a hum, and water going round."""
    r = rng('reactor', n)
    k = t(LOOP)
    x = np.sin(2 * np.pi * 50 * k) + 0.55 * np.sin(2 * np.pi * 100 * k + 1) + 0.18 * np.sin(2 * np.pi * 150 * k + 2)
    x *= 1 + 0.16 * np.sin(2 * np.pi * k / 1.5)
    x += band(pink(r, LOOP), 180, 480) * 0.22 * slow(r, LOOP, 1.5, 0.15)
    return looped(x, 'reactor', -42)


def piston(n):
    """A radial engine and its propeller: a purr with a lilt."""
    r = rng('piston', n)
    p = pulses(r, 72, LOOP, 0.07, (1, 0.9, 1.06, 0.84, 1.1, 0.88, 0.97, 0.8, 1.03), 0.02)
    x = sum(band(p, f * 0.85, f * 1.18, 1) * g for f, g in ((72, 1.0), (144, 0.7), (230, 0.4), (430, 0.2), (760, 0.07)))
    x = x / x.std()
    blade = pulses(r, 32, LOOP, 0.04, (1, 0.94, 0.97, 0.94), 0.006)
    b = band(blade, 24, 210)
    x += b / b.std() * 0.55
    wind = band(pink(r, LOOP), 250, 1300) * (1 + 0.6 * signal.sawtooth(2 * np.pi * 32 * t(LOOP)))
    return looped(x + wind / wind.std() * 0.11, 'piston', -32)


def jet(n):
    """A jet: a wide, low roar. The whine is there, but only just."""
    r = rng('jet', n)
    k = t(LOOP)
    roar = pink(r, LOOP)
    x = band(roar, 45, 420) * slow(r, LOOP, 9, 0.20)
    x = x / x.std()
    hiss = band(roar, 420, 2400) * slow(r, LOOP, 6, 0.10)
    x += hiss / hiss.std() * 0.20
    for f, g in ((1180, 0.020), (1770, 0.010)):
        x += np.sin(2 * np.pi * np.cumsum(f * slow(r, LOOP, 1.0, 0.002)) / RATE) * g
    return looped(x, 'jet', -30)


def rotor(n):
    """A helicopter: blades that beat the air, over a turbine."""
    r = rng('rotor', n)
    beat = 32 / 3                                                  # 16 beats in the 1.5 seconds a piece counts for
    x = np.zeros(int(LOOP * RATE))
    for i in range(int(LOOP * beat) + 1):
        d = 0.085
        slap = band(r.standard_normal(int(d * RATE)), 55, 620) * np.exp(-((t(d) - 0.022) / 0.015) ** 2)
        add(x, slap / np.abs(slap).max(), i / beat, 0.8 * (1 + r.normal(0, 0.05)))
        add(x, sweep(92, 48, 0.09, 0.024), i / beat, 0.95)
    x = x / x.std()
    air = band(pink(r, LOOP), 90, 480)
    x += air / air.std() * 0.32
    k = t(LOOP)
    x += (np.sin(2 * np.pi * 410 * k) * 0.035 + np.sin(2 * np.pi * 820 * k) * 0.015)
    return looped(x, 'rotor', -31)


def tracks(n):
    """Track links over the sprockets, and the road wheels."""
    r = rng('tracks', n)
    rate = 28 / 3                                                  # 14 links in 1.5 seconds
    x = np.zeros(int(LOOP * RATE))
    for i in range(int(LOOP * rate) + 1):
        at = i / rate + abs(r.normal(0, 0.003))
        add(x, ring(r, [r.uniform(0.96, 1.04) * f for f in (265, 610, 1130, 1820)], 0.028, 0.1, 0.02), at, r.uniform(0.35, 0.6))
        add(x, sweep(120, 60, 0.08, 0.02), at, 0.7)
    low = band(brown(r, LOOP), high=150)
    return looped(band(x + low / low.std() * 0.16, 40, 3600), 'tracks', -37)


def water(n):
    """The bow wave along a hull."""
    r = rng('water', n)
    x = band(pink(r, LOOP), 220, 1500) * slow(r, LOOP, 2.2, 0.28)
    x = x / x.std() + band(brown(r, LOOP), 60, 240) * 0.8
    add(x, np.zeros(1))
    y = np.zeros(int(LOOP * RATE))
    bubbles(r, y, 0, LOOP, 40, 0.5)
    return looped(x + y, 'wash', -39)


def wind(n):
    r = rng('wind', n)
    x = band(pink(r, LOOP), 110, 520) * slow(r, LOOP, 1.1, 0.25)
    return looped(x, 'turbine', -41)


def falling(n):
    """An aircraft that nobody flies any more: its engine races, and the air tears at it."""
    r = rng('falling', n)
    long = 1.55
    k = t(long)
    f = (310 + 25 * n) * slow(r, long, 3, 0.02)
    phase = 2 * np.pi * np.cumsum(f) / RATE
    x = sum(np.sin(phase * i + r.uniform(0, 6)) / i ** 1.1 for i in range(1, 7)) * (1 + 0.35 * np.sin(2 * np.pi * 31 * k))
    x = x / x.std()
    air = band(pink(r, long), 140, 1900) * slow(r, long, 8, 0.3)
    x = toned(x * 0.6 + air / air.std(), 'rocket', 9)
    return bump(squash(x, 1.3), 0.6, FADE)


def fire(n):
    """A wreck burns: a low flutter, and things that crack in it."""
    r = rng('fire', n)
    x = band(brown(r, LOOP), 45, 420) * slow(r, LOOP, 7, 0.35)
    x = x / x.std()
    snaps = np.zeros(int(LOOP * RATE))
    for _ in range(46):
        d = r.uniform(0.002, 0.012)
        add(snaps, band(white(r, d + 0.01), 700, 7000)[:int((d + 0.01) * RATE)] * np.exp(-t(d + 0.01) / (d * 0.4)), r.uniform(0, LOOP - 0.05), r.exponential(1.0))
    return looped(x + snaps * 3.2, 'wash', -30)


# name: (what makes it, how many versions, how far it can be heard in blocks at full volume, subtitle)
def catalogue():
    guns = {
        'weapon.machine_gun': (machine_gun, 4, 96, 'Machine gun fires'),
        'weapon.autocannon': (autocannon, 4, 128, 'Autocannon fires'),
        'weapon.autocannon_heavy': (lambda n: autocannon(n, True), 4, 144, 'Autocannon fires'),
        'weapon.gatling': (lambda n: gatling(n, 52, 70), 4, 144, 'Rotary cannon fires'),
        'weapon.gatling_light': (lambda n: gatling(n, 46, 120), 3, 112, 'Rotary gun fires'),
        'weapon.gun': (lambda n: cannon('gun', n, 1.0, 'gun', 2.0), 4, 176, 'Gun fires'),
        'weapon.gun_far': (lambda n: far('gun', n, 1.0), 3, 400, 'Distant gunfire'),
        'weapon.tank_gun': (lambda n: cannon('tank_gun', n, 1.25, 'gun', 2.5), 4, 176, 'Tank gun fires'),
        'weapon.howitzer': (lambda n: cannon('howitzer', n, 1.9, 'heavy', 2.2), 4, 192, 'Howitzer fires'),
        'weapon.heavy_gun': (lambda n: cannon('heavy_gun', n, 2.4, 'heavy', 2.4), 4, 208, 'Heavy gun fires'),
        'weapon.battleship_gun': (lambda n: cannon('battleship_gun', n, 4.0, 'heavy', 2.7), 3, 256, 'Battleship guns fire'),
        'weapon.heavy_gun_far': (lambda n: far('heavy', n, 2.6), 3, 512, 'Distant heavy gunfire'),
        'weapon.railgun': (railgun, 3, 192, 'Railgun fires'),
        'weapon.mortar': (mortar, 3, 112, 'Mortar fires'),
        'weapon.mortar_light': (lambda n: mortar(n, True), 3, 96, 'Mortar fires'),
        'weapon.grenade': (grenade, 3, 80, 'Grenade launcher fires'),
        'weapon.rocket': (lambda n: launch('rocket', n, 0.55), 4, 128, 'Rocket launches'),
        'weapon.missile': (lambda n: launch('missile', n, 1.1), 3, 176, 'Missile launches'),
        'weapon.missile_heavy': (lambda n: launch('missile_heavy', n, 2.1), 3, 256, 'Heavy missile launches'),
        'weapon.torpedo': (torpedo, 3, 96, 'Torpedo launches'),
        'weapon.release': (bomb_release, 3, 32, 'Bomb drops'),
        'weapon.decoy': (decoy, 3, 80, 'Decoy launches'),
        'weapon.laser': (laser, 2, 64, 'Laser hums'),
        'weapon.jammer': (jammer, 2, 48, 'Jammer hums'),
        'weapon.hailer': (hailer, 1, 80, 'Hailer sounds'),
        'weapon.loaded': (loaded, 3, 16, 'Weapon is loaded'),
        'weapon.incoming': (incoming, 3, 72, 'Shell whistles'),
    }
    hits = {
        'hit.explosion_small': (lambda n: explosion('small', n, 0.6), 4, 112, 'Explosion'),
        'hit.explosion': (lambda n: explosion('medium', n, 1.2), 4, 176, 'Explosion'),
        'hit.explosion_large': (lambda n: explosion('large', n, 2.4), 3, 256, 'Large explosion'),
        'hit.explosion_far': (lambda n: far('explosion', n, 1.8), 4, 480, 'Distant explosion'),
        'hit.metal': (lambda n: metal('clang', n, (540, 1190, 1870, 2950, 4210), 0.07, 0.4), 5, 48, 'Armor is hit'),
        'hit.splash_small': (lambda n: splash('small', n, 0.5), 4, 48, 'Splash'),
        'hit.splash': (lambda n: splash('big', n, 1.3), 3, 112, 'Shell hits the water'),
        'hit.under_water': (under_water, 3, 176, 'Underwater explosion'),
        'hit.wreck': (wreck, 3, 128, 'Metal tears'),
    }
    vehicles = {
        'engine.boiler': (boiler, 4, 80, 'Steam engine runs'),
        'engine.diesel': (diesel, 4, 80, 'Diesel engine runs'),
        'engine.turbine': (turbine, 4, 80, 'Gas turbine runs'),
        'engine.reactor': (reactor, 4, 64, 'Reactor hums'),
        'engine.piston': (piston, 4, 144, 'Propeller plane flies'),
        'engine.jet': (jet, 4, 192, 'Jet flies'),
        'engine.rotor': (rotor, 4, 160, 'Helicopter flies'),
        'vehicle.tracks': (tracks, 4, 56, 'Tank tracks clatter'),
        'vehicle.water': (water, 4, 48, 'Bow wave'),
        'vehicle.wind': (wind, 2, 24, 'Wind'),
        'vehicle.horn': (horn, 1, 320, 'Ship\'s horn'),
        'vehicle.falling': (falling, 3, 176, 'Aircraft goes down'),
        'vehicle.fire': (fire, 4, 64, 'Wreck burns'),
        'vehicle.groan': (groan, 3, 160, 'Hull groans'),
        'vehicle.bump': (lambda n: metal('bump', n, (165, 372, 690, 1240), 0.10, 1.6, 'tube'), 3, 64, 'Hull hits something'),
    }
    return {**guns, **hits, **vehicles}


def write(path, x):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    data = (np.clip(x, -1, 1) * 32767).astype('<i2').tobytes()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(RATE), '-ac', '1', '-i', '-', '-c:a', 'libvorbis', '-q:a', '3',
                    '-map_metadata', '-1', '-fflags', '+bitexact', '-flags:a', '+bitexact', '-serial_offset', '1', path], input=data, check=True)


def main(only=None):
    listed = {}
    for name, (make, count, reach, words) in catalogue().items():
        files = []
        for n in range(count):
            file = name.replace('.', '/') + (f'_{n + 1}' if count > 1 else '')
            if only is None or any(o in name for o in only):
                write(os.path.join(OUT, 'sounds', file + '.ogg'), make(n))
            files.append({'name': 'combinedarms:' + file, 'attenuation_distance': reach})
        listed[name] = {'sounds': files, 'subtitle': words}
    with open(os.path.join(OUT, 'sounds.json'), 'w') as f:
        json.dump(listed, f, indent=1)
        f.write('\n')
    print(len(listed), 'sounds written')


if __name__ == '__main__':
    main(sys.argv[1:] or None)
