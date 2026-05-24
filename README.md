# Video Compressor

Multi-threaded batch video compressor that reduces file sizes by iterating through CRF values.

## Features

- Processes all `.mp4` and `.mov` files in a directory
- Uses CRF-based compression to hit a target file size
- Multi-threaded for parallel processing
- CLI interface with configurable options

## Requirements

- Python 3.6+
- moviepy (and ffmpeg on your system)

## Usage

```bash
pip install moviepy
python compressor.py /path/to/videos -o compressed -s 10 -w 4
```

### Arguments

| Argument | Description |
|---|---|
| `input_dir` | Directory with video files (required) |
| `--output-dir, -o` | Output directory (default: `compressed`) |
| `--max-size, -s` | Target max size in MB (default: `10`) |
| `--workers, -w` | Parallel worker count (default: `4`) |