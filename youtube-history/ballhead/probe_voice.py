"""Check whether an edge-tts voice still speaks Russian: python3 probe_voice.py <voice> -> prints 'ok=N/3'."""
import asyncio, ssl, sys, time
import edge_tts, edge_tts.communicate as c

c._SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")   # trust the session proxy CA
LINES = ["Двадцать шестого апреля тысяча девятьсот восемьдесят шестого года.",
         "Город Припять опустел за несколько часов.", "Над станцией поднялось облако."]

async def one(voice, text):
    n = 0
    async for ch in edge_tts.Communicate(text, voice=voice).stream():
        if ch["type"] == "audio": n += len(ch["data"])
    return n > 0

voice = sys.argv[1] if len(sys.argv) > 1 else "fr-FR-RemyMultilingualNeural"
ok = 0
for t in LINES:
    try: ok += asyncio.run(asyncio.wait_for(one(voice, t), 40))
    except Exception as e: print(type(e).__name__, file=sys.stderr)
    time.sleep(3)
print(f"{voice} ok={ok}/3")
