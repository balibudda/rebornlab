# Звук роликов услуг (05.12.2026): свой синтез, без чужой музыки. python3 -I sound.py events.json out.wav
# Бит 112 BPM (бочка, хэт), бас и мягкий пэд по аккордам Am–F–C–G, «вжух» на смене сцены, щелчки клавиш, «поп» карточек, «динь» на цифрах.
import json, sys, wave, numpy as np
SR = 44100
d = json.load(open(sys.argv[1])); T = d['total']; n = int(T * SR) + SR
L = np.zeros(n); R = np.zeros(n)
rng = np.random.default_rng(7)
def add(sig, t, pan=0.0, g=1.0):
    i = int(t * SR); j = min(n, i + len(sig))
    if i >= n: return
    L[i:j] += sig[:j - i] * g * (1 - max(0, pan)); R[i:j] += sig[:j - i] * g * (1 + min(0, pan))
def env(N, a, dcy):
    t = np.arange(N) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / dcy)
def lp(x, k):  # простой фильтр нижних частот
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)): acc += k * (x[i] - acc); y[i] = acc
    return y
bpm = 112; beat = 60 / bpm
# бочка
kN = int(.32 * SR); kt = np.arange(kN) / SR
kick = np.sin(2 * np.pi * np.cumsum(45 + 110 * np.exp(-kt * 28)) / SR) * np.exp(-kt * 9)
# хэт
hN = int(.05 * SR); hat = rng.standard_normal(hN); hat = (hat - lp(hat, .35)) * np.exp(-np.arange(hN) / SR * 90)
chords = [(220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (130.81, 196.0, 261.63), (196.0, 246.94, 293.66)]
roots = [55.0, 43.65, 65.41, 49.0]
b = 0; t = 0.0
while t < T - .2:
    fade = min(1, t / 1.5)
    add(kick, t, 0, .55 * fade)
    add(hat, t + beat / 2, .25, .12 * fade)
    if b % 2 == 1: add(hat, t + beat * .75, -.25, .06 * fade)
    ci = (b // 8) % 4
    if b % 8 == 0:  # пэд на 2 такта
        pN = int(beat * 8 * SR); pt = np.arange(pN) / SR
        pad = sum(np.sin(2 * np.pi * f * pt) + .3 * np.sin(2 * np.pi * f * 2.003 * pt) for f in chords[ci])
        pad *= np.minimum(1, pt / .8) * np.minimum(1, (pN / SR - pt) / .6) / 3
        add(pad, t, 0, .06)
    bN = int(beat * .9 * SR); bt = np.arange(bN) / SR  # бас
    bass = np.tanh(2.2 * np.sin(2 * np.pi * roots[ci] * bt)) * np.exp(-bt * 3.2)
    add(bass, t, 0, .22 * fade)
    b += 1; t += beat
# эффекты
wN = int(.45 * SR); wn = rng.standard_normal(wN); wt = np.arange(wN) / SR
whoosh = (lp(wn, .08) * 3) * (wt / .45) ** 2 * np.exp(-np.maximum(0, wt - .38) * 40)
pN = int(.14 * SR); pt = np.arange(pN) / SR
pop = np.sin(2 * np.pi * (660 + 520 * np.exp(-pt * 40)) * pt) * np.exp(-pt * 30)
cN = int(.025 * SR); click = rng.standard_normal(cN) * np.exp(-np.arange(cN) / SR * 400)
dN = int(.9 * SR); dt = np.arange(dN) / SR
ding = (np.sin(2 * np.pi * 1318.5 * dt) + .6 * np.sin(2 * np.pi * 1975.5 * dt) + .3 * np.sin(2 * np.pi * 2637 * dt)) * np.exp(-dt * 4.5)
tkN = int(.12 * SR); tt = np.arange(tkN) / SR
tick = np.sin(2 * np.pi * 1046.5 * tt) * np.exp(-tt * 28) + .5 * np.sin(2 * np.pi * 1568 * tt) * np.exp(-tt * 34)
for e in d['ev']:
    k, at = e['k'], e['t']
    if k == 'whoosh': add(whoosh, max(0, at - .38), 0, .35 if at > 0 else .0)
    elif k == 'pop': add(pop, at, rng.uniform(-.4, .4), .28)
    elif k == 'key': add(click, at, rng.uniform(-.2, .2), .10)
    elif k == 'ding': add(ding, at, 0, .22)
    elif k == 'tick': add(tick, at, rng.uniform(-.3, .3), .25)
# конец — затухание
end = int(T * SR); fN = int(1.6 * SR)
for ch in (L, R):
    ch[end - fN:end] *= np.linspace(1, 0, fN); ch[end:] = 0
m = max(np.abs(L).max(), np.abs(R).max(), 1e-9)
L = L[:end] / m * .89; R = R[:end] / m * .89
data = (np.stack([L, R], 1) * 32767).astype('<i2')
w = wave.open(sys.argv[2], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data.tobytes()); w.close()
