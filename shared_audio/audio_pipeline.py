"""Shared audio helpers for the horror shorts (backrooms, nightmare, monsters_after_shift, dont_turn_around).

ElevenLabs client (key read from ELEVENLABS_API_KEY only - never hard-coded, never printed),
text-to-speech with timestamps, ffmpeg decode, band-pass filter, per-frame mouth envelope.
Callers set AUDIO, LINES and USAGE_JSON before ensure_lines().
"""
import base64
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
AUDIO = os.path.join(HERE, "audio")
USAGE_JSON = os.path.join(AUDIO, "elevenlabs_usage.json")
SR = 44100
FPS = 30
TTS_MODEL = "eleven_v3"
DESIGN_MODEL = "eleven_ttv_v3"
LINES = []   # (id, scene, speaker, text) - set by the caller
PIPER_DIR = os.path.join(HERE, "piper")
SFX_DIR = os.path.join(HERE, "sfx")


def get_client():
    """Fail early and clearly if the key is missing or the API is unreachable."""
    if not os.environ.get("ELEVENLABS_API_KEY"):
        sys.exit("STOP: ELEVENLABS_API_KEY is not set.\n"
                 "  macOS/Linux:  export ELEVENLABS_API_KEY=\"your_key\"\n"
                 "  Windows:      $env:ELEVENLABS_API_KEY=\"your_key\"   (PowerShell)\n"
                 "Key permissions needed: Text to Speech, Voice Design / Voices (write), Sound Effects.")
    # HTTPS probe through whatever proxy the environment configures (an HTTP error = reachable)
    import urllib.error
    import urllib.request
    try:
        urllib.request.urlopen("https://api.elevenlabs.io/v1/models", timeout=15)
    except urllib.error.HTTPError as e:
        body = e.read(300).decode("utf-8", "ignore").lower()
        if "blocked" in body or "no rule allows host" in body:
            sys.exit("STOP: the network policy blocks api.elevenlabs.io.\n"
                     "Allow HTTPS to api.elevenlabs.io (firewall / proxy allowlist) and retry.")
    except (urllib.error.URLError, OSError) as e:
        sys.exit(f"STOP: cannot reach https://api.elevenlabs.io ({e}).\n"
                 "Allow outbound HTTPS to api.elevenlabs.io in your firewall/proxy/network policy and retry.")
    from elevenlabs.client import ElevenLabs
    return ElevenLabs(api_key=os.environ["ELEVENLABS_API_KEY"])


def _load(path, default):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return default


def _save(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)


def _err(e):
    body = getattr(e, "body", None)
    if isinstance(body, dict) and isinstance(body.get("detail"), dict):
        return body["detail"].get("message", str(e))
    return str(e)[:300]


def ensure_lines(client, voices, usage):
    for lid, _, spk, text in LINES:
        mp3, js = os.path.join(AUDIO, f"{lid}_{spk}.mp3"), os.path.join(AUDIO, f"{lid}_{spk}.json")
        if os.path.exists(mp3) and os.path.exists(js):
            print(f"  cached  {lid}_{spk}.mp3")
            continue
        r = client.text_to_speech.convert_with_timestamps(
            voice_id=voices[spk]["voice_id"], text=text, model_id=TTS_MODEL, output_format="mp3_44100_128")
        with open(mp3, "wb") as f:
            f.write(base64.b64decode(r.audio_base_64))
        a = r.alignment
        _save(js, {"text": text, "chars": list(a.characters), "start": list(a.character_start_times_seconds),
                   "end": list(a.character_end_times_seconds)})
        usage["tts_characters"] += len(text)
        _save(USAGE_JSON, usage)
        print(f"  created {lid}_{spk}.mp3 ({len(text)} chars)")


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).T.copy()


def mouth_envelope(sig):
    """Per-video-frame mouth opening (0..1) from the clip's RMS amplitude."""
    mono = np.abs(sig).mean(axis=0)
    hop = SR // FPS
    n = len(mono) // hop + 1
    rms = np.array([np.sqrt(np.mean(mono[i * hop:(i + 1) * hop] ** 2) + 1e-12) if len(mono[i * hop:(i + 1) * hop]) else 0.0
                    for i in range(n)])
    ref = np.percentile(rms[rms > 1e-4], 90) if (rms > 1e-4).any() else 1.0
    env = np.clip((rms / ref - 0.12) * 1.25, 0, 1)
    env = np.convolve(env, [0.25, 0.5, 0.25], mode="same")
    return env.tolist()


def _bp(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x)).astype(np.float32)
