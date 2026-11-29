"""Offline narration with Piper (fallback when the online TTS is unavailable): python3 ballhead/tts_piper.py <dir>
Writes vo/NN.mp3 + vo/NN.mp3.json like tts.py. Word timings are estimated from the audio: speech segments are found
by energy, and the sentence's words are spread over them in proportion to their length (fine for one-word captions)."""
import json, os, re, subprocess, sys, importlib.util, wave, numpy as np
d = os.path.abspath(sys.argv[1]); VO = f"{d}/vo"; os.makedirs(VO, exist_ok=True)
MODEL = os.environ.get("PIPER_MODEL", "/tmp/claude-0/-home-user-superpowers/39216c6b-1e70-5d70-b2b6-7c03925f51ab/scratchpad/piper/ru_RU-dmitri-medium.onnx")
SPEED = float(os.environ.get("PIPER_SPEED", "0.92"))     # length scale (<1 = faster)
s = importlib.util.spec_from_file_location("s", f"{d}/script.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)

def words_timing(wav, text):
    w = wave.open(wav); sr = w.getframerate(); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    env = np.convolve(np.abs(a), np.ones(sr // 50) / (sr // 50), "same"); on = env > 0.02
    idx = np.where(on)[0]; t0, t1 = (idx[0] / sr, idx[-1] / sr) if len(idx) else (0, len(a) / sr)
    toks = [t for t in re.findall(r"\S+", text)]; L = [len(re.sub(r"[^\wёЁ]", "", t)) + 2 for t in toks]; tot = sum(L)
    out, t = [], t0
    for tok, l in zip(toks, L):
        dur = (t1 - t0) * l / tot; out.append({"w": tok, "s": t, "d": dur * 0.9}); t += dur
    return out, len(a) / sr

for n, text, *_ in m.SCENES:
    out = f"{VO}/{n:02d}.mp3"
    if os.path.exists(out + ".json") and json.load(open(out + ".json")).get("text") == text: continue
    wav = f"{VO}/{n:02d}.wav"
    subprocess.run([sys.executable, "-m", "piper", "-m", MODEL, "-f", wav, "--length-scale", str(SPEED)], input=text.encode(), check=True, capture_output=True)
    words, dur = words_timing(wav, text)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav, "-ar", "48000", "-b:a", "128k", out], check=True); os.remove(wav)
    json.dump({"text": text, "dur": dur, "words": words}, open(out + ".json", "w"), ensure_ascii=False)
    print(n, "ok", round(dur, 2), flush=True)
