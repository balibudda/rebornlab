#!/usr/bin/env python3
# 05.12.2026 (Ник: «голос отличный — можно его использовать»): озвучка Николя Аи через ElevenLabs.
# Работает на sites (из России ElevenLabs закрыт). Путь: браузер → rebornlab.ru/api/tts (ru, nginx) → api.rebornlab.ru/tts (только с IP ru) → сюда.
# GET /tts?t=<текст> → audio/mpeg (поток). Лимиты: 450 знаков на фразу, на человека и на сутки — ниже. Кэш одинаковых фраз — на диске.
import hashlib, json, os, re, threading, time, urllib.parse, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ENV = dict(l.strip().split('=', 1) for l in open('/etc/rl-tts.env') if '=' in l and not l.startswith('#'))
KEY, VOICE = ENV['ELEVEN_KEY'], ENV['ELEVEN_VOICE']
MODEL = ENV.get('ELEVEN_MODEL', 'eleven_multilingual_v2')
DAY_LIMIT = int(ENV.get('DAY_LIMIT', '20000'))      # знаков в сутки на всех
IP_LIMIT = int(ENV.get('IP_LIMIT', '2500'))         # знаков в сутки на одного посетителя
MAXLEN = 450
CACHE = '/var/cache/rl-tts'; os.makedirs(CACHE, exist_ok=True)
STATE = '/var/lib/rl-tts/usage.json'; os.makedirs(os.path.dirname(STATE), exist_ok=True)
lock = threading.Lock()

def load():
    try: return json.load(open(STATE))
    except Exception: return {}
usage = load()

# ударения и произношение: латиница и контакты — по-русски
SAY = [
    (r'https?://\S+', 'ссылка в чате'),
    (r'info@rebornlab\.ru', 'инфо собака реборнлаб точка ру'),
    (r'@rebornlab_bot\b', 'наш бот в телеграме'),
    (r'@Reborn_Lab\b', 'Реборн Лаб'),
    (r'\brebornlab\.ru\b', 'реборнлаб точка ру'),
    (r'\bREBORN LAB\b|\bReborn ?Lab\b|\bRebornLab\b', 'Реборн Лаб'),
    (r'\bTelegram\b', 'Телеграм'), (r'\bWhatsApp\b', 'Ватсап'),
    (r'\bWordPress\b', 'Ворд-пресс'), (r'\bBeget\b', 'Бегет'), (r'\bTimeweb\b', 'Таймвеб'), (r'\bREG\.RU\b', 'Рег ру'),
    (r'\bSSL\b', 'эс-эс-эль'), (r'\bDNS\b', 'ди-эн-эс'), (r'\bIP\b', 'ай-пи'), (r'\bSEO\b', 'сео'), (r'\bИИ\b', 'и-и'),
    (r'\*\*|__|`|#', ''), (r'\s+', ' '),
]
def clean(t):
    for a, b in SAY: t = re.sub(a, b, t, flags=re.I)
    t = t.strip()
    if len(t) > MAXLEN:
        cut = t[:MAXLEN]; m = max(cut.rfind('. '), cut.rfind('! '), cut.rfind('? '))
        t = (cut[:m + 1] if m > 100 else cut.rsplit(' ', 1)[0]) + ' Остальное — в чате.'
    return t

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def deny(self, code, msg):
        b = msg.encode(); self.send_response(code); self.send_header('Content-Type', 'text/plain; charset=utf-8'); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        if u.path == '/tts/health': return self.deny(200, 'ok')
        if u.path != '/tts': return self.deny(404, 'нет')
        t = clean(urllib.parse.parse_qs(u.query).get('t', [''])[0])
        if len(t) < 2: return self.deny(400, 'пусто')
        h = hashlib.sha1((VOICE + MODEL + t).encode()).hexdigest(); fp = f'{CACHE}/{h}.mp3'
        if os.path.exists(fp):
            data = open(fp, 'rb').read(); self.send_response(200); self.send_header('Content-Type', 'audio/mpeg'); self.send_header('Content-Length', str(len(data))); self.send_header('Cache-Control', 'public, max-age=86400'); self.end_headers(); self.wfile.write(data); return
        ip = self.headers.get('X-Real-IP', '?'); day = time.strftime('%Y-%m-%d'); n = len(t)
        with lock:
            global usage
            if usage.get('day') != day: usage = {'day': day, 'all': 0, 'ip': {}}
            if usage['all'] + n > DAY_LIMIT: return self.deny(429, 'лимит на сутки')
            if usage['ip'].get(ip, 0) + n > IP_LIMIT: return self.deny(429, 'лимит на посетителя')
            usage['all'] += n; usage['ip'][ip] = usage['ip'].get(ip, 0) + n
            json.dump(usage, open(STATE, 'w'))
        body = json.dumps({'text': t, 'model_id': MODEL, 'voice_settings': {'stability': 0.5, 'similarity_boost': 0.8}}).encode()
        rq = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/stream?output_format=mp3_44100_64', data=body, headers={'xi-api-key': KEY, 'Content-Type': 'application/json', 'Accept': 'audio/mpeg'})
        try: r = urllib.request.urlopen(rq, timeout=30)
        except Exception as e:
            with lock: usage['all'] -= n; usage['ip'][ip] -= n; json.dump(usage, open(STATE, 'w'))
            return self.deny(502, 'озвучка недоступна')
        self.send_response(200); self.send_header('Content-Type', 'audio/mpeg'); self.send_header('Cache-Control', 'public, max-age=86400'); self.end_headers()
        buf = bytearray()
        try:
            while True:
                c = r.read(8192)
                if not c: break
                buf += c; self.wfile.write(c); self.wfile.flush()
        except Exception: pass
        if len(buf) > 2000:
            open(fp + '.tmp', 'wb').write(buf); os.replace(fp + '.tmp', fp)

ThreadingHTTPServer(('127.0.0.1', int(ENV.get('PORT', '8160'))), H).serve_forever()
