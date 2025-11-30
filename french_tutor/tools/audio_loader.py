# tools/audio/audio_loader.py
def load_audio_bytes(path: str) -> bytes:
    """
    Minimal helper: load audio file as bytes for STT tool.
    Accepts .wav, .mp3 — you may convert to required sample rate upstream.
    """
    with open(path, "rb") as f:
        return f.read()
