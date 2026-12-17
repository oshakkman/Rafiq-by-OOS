"""OOS launch music: original tech-house beds, synthesised from scratch (no samples, no licences needed).
Usage:  python3 oos-community/music.py <out.wav> <seconds> <mood> [hit_seconds] [seed]
  mood: deep | drive | bright | launch
  hit_seconds: when the end card lands (a soft impact + the beat opens up)
"""
import sys, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
MOODS = {  # bpm, root midi, scale, progression (scale degrees), layers
    'deep':   dict(bpm=122, root=45, minor=True,  prog=[0, 5, 3, 6], pad=.9, stab=.25, pluck=0,  hat=.8),
    'drive':  dict(bpm=126, root=43, minor=True,  prog=[0, 0, 5, 6], pad=.4, stab=.8, pluck=.3, hat=1),
    'bright': dict(bpm=124, root=48, minor=False, prog=[0, 4, 5, 3], pad=.6, stab=.5, pluck=.8, hat=.9),
    'launch': dict(bpm=124, root=45, minor=True,  prog=[0, 5, 2, 6], pad=.8, stab=.6, pluck=.6, hat=1),
}
MAJ, MIN = [0, 2, 4, 5, 7, 9, 11], [0, 2, 3, 5, 7, 8, 10]
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

def env(n, a, d, s=0., r=0., sus=None):
    """Simple AD(S)R envelope in samples."""
    a, d = max(1, int(a * SR)), max(1, int(d * SR))
    e = np.zeros(n)
    e[:min(a, n)] = np.linspace(0, 1, a)[:n]
    if a < n:
        k = min(d, n - a)
        e[a:a + k] = 1 + (s - 1) * (1 - np.exp(-5 * np.arange(k) / d))
        if a + d < n: e[a + d:] = s
    return e

def lp(x, f, o=2): return sosfilt(butter(o, min(f, SR / 2 - 100) / (SR / 2), 'low', output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f / (SR / 2), 'high', output='sos'), x)
def bp(x, f1, f2): return sosfilt(butter(2, [f1 / (SR / 2), f2 / (SR / 2)], 'band', output='sos'), x)

def saw(f, n, rng, detune=0.):
    t = np.arange(n) / SR
    ph = rng.random()
    return 2 * ((t * f * (1 + detune) + ph) % 1) - 1

def kick(n):
    t = np.arange(n) / SR
    f = 46 + 110 * np.exp(-t * 32)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
    x += .25 * np.random.default_rng(1).standard_normal(n) * np.exp(-t * 400)
    return np.tanh(1.6 * x)

def build(seconds, mood='launch', hit=None, seed=0):
    M = MOODS[mood]; rng = np.random.default_rng(seed)
    bpm = M['bpm']; beat = 60 / bpm; step = beat / 4
    N = int(seconds * SR) + SR  # 1 s tail
    L, R = np.zeros(N), np.zeros(N)
    def add(x, at, gain=1., pan=0.):
        i = int(at * SR)
        if i >= N: return
        x = x[:N - i]
        L[i:i + len(x)] += x * gain * (1 - max(0, pan)); R[i:i + len(x)] += x * gain * (1 + min(0, pan))
    scale = MIN if M['minor'] else MAJ
    def chord(deg):
        return [M['root'] + 12 + scale[(deg + k) % 7] + 12 * ((deg + k) // 7) for k in (0, 2, 4, 6)]
    intro = 2 * beat if seconds < 20 else 8 * beat  # short filtered intro, then the drop
    hit = hit if hit is not None else seconds - 1.2
    nsteps = int(seconds / step) + 1
    # sidechain curve (pumps every beat)
    sc = np.ones(N); kl = int(beat * SR)
    pump = 1 - .75 * np.exp(-np.arange(kl) / (SR * .07))
    for b in range(int(seconds / beat) + 2):
        i = int(b * beat * SR)
        if i < N: sc[i:i + kl] = pump[:N - i]
    K = kick(int(.45 * SR))
    hatN = rng.standard_normal(int(.25 * SR))
    for s in range(nsteps):
        t = s * step
        if t >= seconds: break
        b16 = s % 16; b4 = s % 4
        bar = int(t / (4 * beat))
        afterHit = t >= hit
        drop = t >= intro
        # kick: four on the floor after the intro, drops out for half a bar before the hit
        if b4 == 0 and drop and not (hit - 2 * beat <= t < hit):
            add(K, t, .62)
        # open hat on the off-beat
        if b4 == 2 and drop:
            h = hp(hatN[:int(.18 * SR)], 7000) * env(int(.18 * SR), .001, .12)
            add(h, t, .22 * M['hat'], pan=.15)
        # closed 16ths
        if b4 in (1, 3) and drop:
            h = hp(hatN[:int(.05 * SR)], 9000) * env(int(.05 * SR), .001, .03)
            add(h, t, .1 * M['hat'], pan=-.2)
        # clap on 2 and 4
        if b16 in (4, 12) and drop:
            c = bp(rng.standard_normal(int(.25 * SR)), 900, 2600) * env(int(.25 * SR), .002, .14)
            add(c, t, .35); add(c * .5, t + .012, .3)
        # bass: off-beat 8ths, root of the chord
        if b4 == 2 and drop:
            deg = M['prog'][bar % 4]
            f = hz(M['root'] - 12 + scale[deg % 7])
            n = int(step * 1.6 * SR)
            x = lp(saw(f, n, rng) + .5 * np.sin(2 * np.pi * f * np.arange(n) / SR), 420) * env(n, .004, .18, .3)
            add(np.tanh(2.2 * x), t, .46)
    # pads + stabs per bar
    nb = int(seconds / (4 * beat)) + 2
    for bar in range(nb):
        t = bar * 4 * beat
        if t >= seconds: break
        notes = chord(M['prog'][bar % 4])
        n = int(4 * beat * SR)
        if M['pad']:
            pad = sum(saw(hz(m), n, rng, d) for m in notes for d in (-.004, .004)) / 8
            cut = 600 + 2600 * min(1, max(0, t / intro)) if t < intro else 2600
            x = lp(pad, cut, 2) * env(n, .25, .5, .8)
            add(x, t, .24 * M['pad'], pan=-.3); add(np.roll(x, 300), t, .24 * M['pad'], pan=.3)
        if M['stab'] and t + 1.5 * beat >= intro:
            for off in (.0, 1.5, 3.0) if mood != 'deep' else (1.0, 3.0):
                sn = int(.3 * SR)
                st = sum(saw(hz(m + 12), sn, rng, d) for m in notes[:3] for d in (-.006, .006)) / 6
                add(lp(st, 3200) * env(sn, .003, .16), t + off * beat, .26 * M['stab'], pan=.25 if off else -.25)
        if M['pluck'] and t >= intro:
            arp = notes + [notes[1] + 12]
            for k in range(8):
                pn = int(.22 * SR); m = arp[(k * 3) % len(arp)] + 12
                x = lp(saw(hz(m), pn, rng), 4200) * env(pn, .002, .09)
                add(x, t + k * beat / 2 + beat / 4, .13 * M['pluck'], pan=(-.4, .4)[k % 2])
    # riser into the drop and impact at the hit
    rn = int(intro * SR)
    riser = hp(rng.standard_normal(rn), 2000) * np.linspace(0, 1, rn) ** 2
    add(riser, 0, .05)
    imp_n = int(2.2 * SR); ti = np.arange(imp_n) / SR
    boom = np.sin(2 * np.pi * np.cumsum(40 + 60 * np.exp(-ti * 9)) / SR) * np.exp(-ti * 2.2)
    crash = hp(rng.standard_normal(imp_n), 5000) * np.exp(-ti * 2.6)
    add(.7 * boom + .18 * crash, hit, .8)
    # sidechain the music bed (not the kick, which is already in) — approximate by pumping everything lightly
    L *= .65 + .35 * sc; R *= .65 + .35 * sc
    # small room reverb
    irn = int(1.1 * SR); ir = rng.standard_normal(irn) * np.exp(-np.arange(irn) / (SR * .25)); ir /= np.abs(ir).sum() / 6
    L = L + .18 * fftconvolve(L, ir)[:N]; R = R + .18 * fftconvolve(R, ir[::-1])[:N]
    out = np.stack([L, R], 1)[:int((seconds + .05) * SR)]
    fade = int(.6 * SR); out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    out[:int(.03 * SR)] *= np.linspace(0, 1, int(.03 * SR))[:, None]
    out = np.tanh(out * 1.3) / np.tanh(1.3)
    return out / (np.abs(out).max() + 1e-9) * .89

def write(path, x):
    import wave
    y = (np.clip(x, -1, 1) * 32767).astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())

if __name__ == '__main__':
    out, sec, mood = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    hit = float(sys.argv[4]) if len(sys.argv) > 4 else None
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    write(out, build(sec, mood, hit, seed))
