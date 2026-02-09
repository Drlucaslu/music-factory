#!/usr/bin/env python3
"""
Unified Music Generator — Generate 1000 tracks using ACE-Step 1.5.

Handles both instrumental BGM and vocal tracks from tracks_1000.json.

Usage:
    # From the music/ directory, using ACE-Step's venv:
    ACE-Step-1.5/.venv/bin/python generate_ace.py --dry-run
    ACE-Step-1.5/.venv/bin/python generate_ace.py
    ACE-Step-1.5/.venv/bin/python generate_ace.py --only 0 1 2
    ACE-Step-1.5/.venv/bin/python generate_ace.py --range 100-199
    ACE-Step-1.5/.venv/bin/python generate_ace.py --start 500
    ACE-Step-1.5/.venv/bin/python generate_ace.py --category "Upbeat Pop"

    # Background generation (nohup):
    nohup ACE-Step-1.5/.venv/bin/python generate_ace.py > logs/generate.log 2>&1 &
"""

import json
import csv
import sys
import os
import time
import shutil
import logging
import argparse
from pathlib import Path
from datetime import datetime

# Add ACE-Step to path
ACESTEP_DIR = Path(__file__).parent / "ACE-Step-1.5"
sys.path.insert(0, str(ACESTEP_DIR))

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).parent
TRACKS_FILE = BASE_DIR / "tracks_1000.json"
OUTPUT_DIR = BASE_DIR / "output"
LOGS_DIR = BASE_DIR / "logs"
CSV_FILE = BASE_DIR / "bgm_catalog.csv"
CHECKPOINTS_DIR = ACESTEP_DIR / "checkpoints"
ACE_TEMP_DIR = BASE_DIR / "ace_temp"

MAX_RETRIES = 2
BATCH_SIZE = 1  # MPS safe value

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------
LOGS_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)
ACE_TEMP_DIR.mkdir(exist_ok=True)

log_file = LOGS_DIR / f"generate_{datetime.now():%Y%m%d_%H%M%S}.log"
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler(log_file, encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)
log = logging.getLogger("ace_generator")

# ---------------------------------------------------------------------------
# CSV catalog
# ---------------------------------------------------------------------------
CSV_FIELDS = [
    "track_id", "title", "category", "mood", "instruments",
    "use_case", "bpm", "energy_level", "duration_s", "filename",
    "model", "voice_type", "generated_at",
]


def append_csv_row(row: dict):
    write_header = not CSV_FILE.exists() or CSV_FILE.stat().st_size == 0
    with open(CSV_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        if write_header:
            writer.writeheader()
        writer.writerow(row)


# ---------------------------------------------------------------------------
# File naming and skip logic
# ---------------------------------------------------------------------------
def make_filename(track: dict, ext: str = "mp3") -> str:
    safe_title = track["title"].replace(" ", "_").replace("'", "").replace('"', "")
    return f"{track['track_id']}_{safe_title}_{track['bpm']}bpm.{ext}"


def track_already_done(track: dict) -> bool:
    for ext in ("mp3", "wav", "flac"):
        if (OUTPUT_DIR / make_filename(track, ext)).exists():
            return True
    return False


# ---------------------------------------------------------------------------
# Model initialization
# ---------------------------------------------------------------------------
def init_models():
    """Initialize ACE-Step DiT and LLM handlers."""
    from acestep.handler import AceStepHandler
    from acestep.llm_inference import LLMHandler

    log.info("Initializing ACE-Step DiT model...")
    dit_handler = AceStepHandler()
    status, ok = dit_handler.initialize_service(
        project_root=str(CHECKPOINTS_DIR),
        config_path="acestep-v15-turbo",
        device="auto",
    )
    log.info("DiT init: %s (ok=%s)", status, ok)

    log.info("Initializing ACE-Step 5Hz LM...")
    llm_handler = LLMHandler()
    status, ok = llm_handler.initialize(
        checkpoint_dir=str(CHECKPOINTS_DIR),
        lm_model_path="acestep-5Hz-lm-1.7B",
        backend="vllm",  # auto-selects MLX on Apple Silicon
        device="auto",
    )
    log.info("LLM init: %s (ok=%s)", status, ok)

    return dit_handler, llm_handler


# ---------------------------------------------------------------------------
# Generation
# ---------------------------------------------------------------------------
def generate_one(dit_handler, llm_handler, track: dict, save_dir: str) -> dict:
    """Generate a single track (instrumental or vocal) using ACE-Step 1.5."""
    from acestep.inference import GenerationParams, GenerationConfig, generate_music

    is_instrumental = track.get("instrumental", True)
    voice_type = track.get("voice_type", "")
    track_type = "INST" if is_instrumental else f"VOCAL({voice_type})"

    log.info("Generating %s: %s [%s] %ds",
             track["track_id"], track["title"], track_type, track["duration"])
    log.info("  Prompt: %s", track["prompt"])

    if not is_instrumental:
        lyrics = track.get("lyrics", "")
        log.info("  Lyrics: %s", lyrics[:100] + ("..." if len(lyrics) > 100 else ""))
    else:
        lyrics = "[Instrumental]"

    params = GenerationParams(
        caption=track["prompt"],
        lyrics=lyrics,
        instrumental=is_instrumental,
        bpm=track["bpm"],
        duration=track["duration"],
        vocal_language="en",
        task_type="text2music",
        thinking=True,
        inference_steps=8,  # turbo model uses 8 steps
    )

    config = GenerationConfig(
        batch_size=BATCH_SIZE,
        audio_format="mp3",
        use_random_seed=True,
    )

    t0 = time.time()
    result = generate_music(dit_handler, llm_handler, params, config, save_dir=save_dir)
    elapsed = time.time() - t0

    if not result.success:
        raise RuntimeError(f"Generation failed: {result.error or result.status_message}")

    if not result.audios:
        raise RuntimeError("No audio generated")

    audio = result.audios[0]
    if audio.get("silent"):
        raise RuntimeError("Generated audio is silent")

    src_path = audio.get("path", "")
    log.info("  Generated in %.1fs: %s", elapsed, src_path)

    # Copy to output directory with proper naming
    target_name = make_filename(track, "mp3")
    target_path = OUTPUT_DIR / target_name

    if src_path and os.path.exists(src_path):
        shutil.copy2(src_path, str(target_path))
        size_mb = target_path.stat().st_size / 1e6
        log.info("  Saved: %s (%.1f MB)", target_name, size_mb)
    else:
        raise RuntimeError(f"Output file not found: {src_path}")

    return {
        "track_id": track["track_id"],
        "title": track["title"],
        "category": track["category"],
        "mood": track["mood"],
        "instruments": track["instruments"],
        "use_case": track["use_case"],
        "bpm": track["bpm"],
        "energy_level": track["energy_level"],
        "duration_s": track["duration"],
        "filename": target_name,
        "model": "ACE-Step-1.5-turbo",
        "voice_type": voice_type,
        "generated_at": datetime.now().isoformat(),
    }


# ---------------------------------------------------------------------------
# Progress display
# ---------------------------------------------------------------------------
def format_eta(seconds):
    """Format seconds as HH:MM:SS."""
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = int(seconds % 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(
        description="Generate music tracks using ACE-Step 1.5",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --dry-run                  Preview all tracks
  %(prog)s --only 0 1 2              Generate specific indices
  %(prog)s --range 100-199           Generate a range
  %(prog)s --start 500               Start from index 500
  %(prog)s --category "Lo-fi & Study" Generate one category
  %(prog)s --force --only 42         Regenerate track 42
        """,
    )
    parser.add_argument("--dry-run", action="store_true",
                        help="Preview only, don't generate")
    parser.add_argument("--start", type=int, default=0,
                        help="Start from this index (0-based)")
    parser.add_argument("--only", type=int, nargs="+",
                        help="Generate only these specific indices")
    parser.add_argument("--range", type=str,
                        help="Index range, e.g. '100-199'")
    parser.add_argument("--category", type=str,
                        help="Generate only tracks in this category")
    parser.add_argument("--force", action="store_true",
                        help="Overwrite existing files")
    parser.add_argument("--tracks-file", type=str, default=str(TRACKS_FILE),
                        help="Path to tracks JSON file")
    args = parser.parse_args()

    # Load tracks
    tracks_path = Path(args.tracks_file)
    with open(tracks_path, encoding="utf-8") as f:
        tracks = json.load(f)
    log.info("Loaded %d track definitions from %s", len(tracks), tracks_path.name)

    # Determine which indices to process
    if args.only:
        indices = [i for i in args.only if 0 <= i < len(tracks)]
    elif args.range:
        parts = args.range.split("-")
        start = int(parts[0])
        end = int(parts[1]) + 1 if len(parts) > 1 else start + 1
        indices = list(range(max(0, start), min(end, len(tracks))))
    else:
        indices = list(range(args.start, len(tracks)))

    # Filter by category if specified
    if args.category:
        indices = [i for i in indices if tracks[i]["category"] == args.category]
        log.info("Filtered to category '%s': %d tracks", args.category, len(indices))

    if not indices:
        log.info("No tracks to process.")
        return

    # --- Dry run mode ---
    if args.dry_run:
        pending = 0
        for i in indices:
            t = tracks[i]
            done = "DONE" if track_already_done(t) else "PENDING"
            is_inst = t.get("instrumental", True)
            type_str = "INST" if is_inst else f"VOCAL({t.get('voice_type', '?')})"

            if done == "PENDING":
                pending += 1

            print(f"[{done}] #{i:4d} {t['track_id']} | {t['title']:<25s} | "
                  f"{t['category']:<25s} | {type_str:<18s} | {t['duration']}s | {t['bpm']}bpm")

            if not is_inst and t.get("lyrics"):
                lyrics_preview = t["lyrics"].replace("\n", " ")[:80]
                print(f"         Lyrics: {lyrics_preview}...")

        done_count = len(indices) - pending
        total_pending_dur = sum(tracks[i]["duration"] for i in indices if not track_already_done(tracks[i]))
        # ~3 min per track on MPS (LM + DiT + VAE), regardless of duration
        est_hours = (pending * 3) / 60  # 3 min per track

        print(f"\n{'='*70}")
        print(f"Total: {len(indices)} tracks | Done: {done_count} | Pending: {pending}")
        print(f"Pending duration: {total_pending_dur/3600:.1f}h of audio")
        print(f"Estimated generation time: ~{est_hours:.0f}h (at ~3 min/track)")
        return

    # --- Initialize models ---
    log.info("=" * 60)
    log.info("Starting generation: %d tracks", len(indices))
    dit_handler, llm_handler = init_models()

    save_dir = str(ACE_TEMP_DIR)

    generated = 0
    skipped = 0
    failed = 0
    gen_times = []

    start_time = time.time()

    for seq, i in enumerate(indices):
        track = tracks[i]
        tid = track["track_id"]

        # Breakpoint resume: skip existing files
        if not args.force and track_already_done(track):
            log.info("SKIP %s (exists)", tid)
            skipped += 1
            continue

        # Retry loop
        for attempt in range(1, MAX_RETRIES + 1):
            try:
                row = generate_one(dit_handler, llm_handler, track, save_dir)
                append_csv_row(row)
                generated += 1

                # Track generation time for ETA
                elapsed = time.time() - start_time
                gen_times.append(elapsed / max(generated, 1))

                break
            except Exception as e:
                log.error("FAIL %s (attempt %d/%d): %s", tid, attempt, MAX_RETRIES, e)
                if attempt < MAX_RETRIES:
                    log.info("  Retrying in 10s...")
                    time.sleep(10)
                else:
                    failed += 1

        # Progress report
        total_done = generated + skipped + failed
        remaining = len(indices) - total_done
        elapsed_total = time.time() - start_time

        if generated > 0:
            avg_time = elapsed_total / generated
            eta = avg_time * remaining
            eta_str = format_eta(eta)
        else:
            eta_str = "N/A"

        log.info("Progress: %d/%d (gen=%d skip=%d fail=%d) | ETA: %s",
                 total_done, len(indices), generated, skipped, failed, eta_str)

    # --- Summary ---
    total_elapsed = time.time() - start_time
    log.info("=" * 60)
    log.info("DONE!")
    log.info("  Generated: %d", generated)
    log.info("  Skipped:   %d", skipped)
    log.info("  Failed:    %d", failed)
    log.info("  Time:      %s", format_eta(total_elapsed))
    log.info("  Output:    %s", OUTPUT_DIR)
    log.info("  Catalog:   %s", CSV_FILE)
    log.info("  Log:       %s", log_file)


if __name__ == "__main__":
    main()
