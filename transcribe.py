#!/usr/bin/env python3
"""
Speech Transcriber — Whisper-inspired CLI, bilingual (ES/EN) theme.
Original implementation. Real mode uses local `whisper` if installed; otherwise
offline demo mode shows the pipeline. No secrets, no network.
"""
import argparse

def transcribe_real(path, language):
    import whisper
    model = whisper.load_model("base")
    return model.transcribe(path, language=language, verbose=False)["text"]

def demo_pipeline(language):
    print("=" * 60)
    print(f"WHISPER-INSPIRED PIPELINE (lang={language}, OFFLINE DEMO)")
    print("=" * 60)
    steps = [
        f"load audio '{ 'clip.wav' }' (16kHz mono)",
        "chunk into 30s windows with 1s overlap",
        "log-Mel spectrogram per chunk",
        "encoder → decoder with language hint",
        "beam-search decode + timestamp alignment",
    ]
    for i, s in enumerate(steps, 1):
        print(f"  [{i}] {s}")
    sample = ("[ES] Hola, este es un ejemplo de transcripción."
              if language == "es" else
              "[EN] Hello, this is an example transcript.")
    print(f"\n  -> transcript: {sample}")
    print("=" * 60)

def main():
    ap = argparse.ArgumentParser(description="Speech Transcriber")
    ap.add_argument("--file")
    ap.add_argument("--language", default="en")
    ap.add_argument("--demo", action="store_true")
    args = ap.parse_args()

    if args.demo or not args.file:
        demo_pipeline(args.language)
        return
    try:
        text = transcribe_real(args.file, args.language)
        print(text)
    except ImportError:
        print("[whisper not installed — running demo mode]")
        demo_pipeline(args.language)

if __name__ == "__main__":
    main()
