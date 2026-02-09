# music-factory

Batch generate 1000 AI music tracks (instrumental BGM + vocal songs) using [ACE-Step 1.5](https://github.com/ace-step/ACE-Step-1.5) on Apple Silicon Mac.

批量生成 1000 首 AI 音乐（器乐 BGM + 人声歌曲），基于 ACE-Step 1.5，适配 Apple Silicon Mac。

---

## Features / 功能

- **1000 tracks**: 700 instrumental BGM + 300 vocal songs across 35 categories
- **One-click setup**: `setup.sh` handles everything — clone, install, download models
- **Resume-friendly**: skip already-generated tracks, resume from any point
- **Apple Silicon optimized**: runs on MPS (Metal Performance Shaders)

| Type | Categories | Tracks per Category | Total |
|------|-----------|-------------------|-------|
| Instrumental BGM | 20 | 35 | 700 |
| Vocal Songs | 15 | 20 | 300 |

## Requirements / 系统要求

- **macOS** with **Apple Silicon** (M1/M2/M3/M4)
- **16 GB+ RAM** (32 GB recommended)
- **~15 GB disk** for ACE-Step repo + model checkpoints
- **Git** and internet connection

## Quick Start / 快速开始

```bash
git clone https://github.com/Drlucaslu/music-factory.git
cd music-factory
bash setup.sh
```

`setup.sh` will automatically:
1. Check macOS + Apple Silicon
2. Install [uv](https://github.com/astral-sh/uv) (if not present)
3. Clone ACE-Step-1.5 repository
4. Install Python dependencies (`uv sync`)
5. Download model checkpoints (~9.4 GB)
6. Generate `tracks_1000.json` metadata
7. Create runtime directories

## Usage / 使用方法

All commands use ACE-Step's virtual environment:

```bash
# Dry-run — preview track list without generating audio
ACE-Step-1.5/.venv/bin/python generate_ace.py --dry-run

# Generate a few test tracks (e.g. first 5)
ACE-Step-1.5/.venv/bin/python generate_ace.py --range 0-4

# Generate all 1000 tracks
ACE-Step-1.5/.venv/bin/python generate_ace.py

# Resume from track #500
ACE-Step-1.5/.venv/bin/python generate_ace.py --start 500

# Generate a specific category
ACE-Step-1.5/.venv/bin/python generate_ace.py --category "Upbeat Pop"

# Background generation with logging
nohup ACE-Step-1.5/.venv/bin/python generate_ace.py > logs/generate.log 2>&1 &
```

## Track Categories / 曲目分类

### Instrumental BGM (20 categories / 20 个器乐分类)

Upbeat Pop, Chill & Lounge, Cinematic Epic, Acoustic Folk, Lo-fi Hip Hop, Corporate & Tech, Ambient & Atmospheric, Jazz & Swing, Tropical & Latin, Retro & Synthwave, Classical Crossover, Indie & Dream Pop, World & Ethnic, EDM & Festival, Blues & Soul, Funk & Groove, Reggae & Dub, Romantic & Wedding, Horror & Dark, Comedy & Quirky

### Vocal Songs (15 categories / 15 个人声分类)

Pop Ballad, R&B/Soul, Indie Folk, Rock Anthem, Hip-Hop, Jazz Vocal, Country, Electronic Pop, Latin Pop, K-Pop, Musical Theater, Gospel/Spiritual, Bossa Nova, Alternative, Children's Song

## Project Structure / 项目结构

```
music-factory/
├── setup.sh              # One-click setup script
├── build_tracks.py       # Generate tracks_1000.json metadata
├── generate_ace.py       # Main generation script
├── tracks_1000.json      # Pre-generated track metadata
├── README.md
├── LICENSE
├── .gitignore
├── ACE-Step-1.5/         # (cloned by setup.sh, not in repo)
├── output/               # Generated audio files
├── logs/                 # Generation logs
└── ace_temp/             # Temporary files during generation
```

## FAQ / 常见问题

**Q: How long does generation take? / 生成需要多久？**
A: On M1 Max, roughly 2-3 minutes per track. All 1000 tracks take ~30-50 hours. Use `--range` or `--start` to generate in batches.

**Q: Can I customize the track list? / 可以自定义曲目吗？**
A: Yes — edit `build_tracks.py` to change categories, moods, instruments, BPM, etc., then re-run `python build_tracks.py` to regenerate `tracks_1000.json`.

**Q: Where are the generated files? / 生成的文件在哪？**
A: In the `output/` directory, organized by category folders.

**Q: How to check progress? / 如何查看进度？**
A: Check `logs/` for generation logs, or run with `--dry-run` to see which tracks are already completed.

**Q: MPS out of memory? / MPS 内存不足？**
A: Close other applications to free RAM. The script uses `batch_size=1` for MPS safety. 32 GB RAM is recommended.

## License

MIT License. See [LICENSE](LICENSE).

## Acknowledgments

- [ACE-Step 1.5](https://github.com/ace-step/ACE-Step-1.5) — the AI music generation model
