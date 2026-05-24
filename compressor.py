import os
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from moviepy.editor import VideoFileClip


def encode_video(input_path, output_path, crf_value, preset='ultrafast'):
    try:
        with VideoFileClip(input_path) as clip:
            clip.write_videofile(
                output_path,
                codec='libx264',
                preset=preset,
                ffmpeg_params=['-crf', str(crf_value)],
                audio_codec='aac',
                verbose=False,
                logger=None
            )
        size = os.path.getsize(output_path)
        return size
    except Exception as e:
        print(f"Error encoding {input_path} with crf={crf_value}: {e}")
        return None


def process_file(file_path, max_size, output_dir):
    name, ext = os.path.splitext(os.path.basename(file_path))
    ext_lower = ext.lower()

    if ext_lower not in ['.mp4', '.mov']:
        return

    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, f"{name}_small{ext_lower}")

    initial_crf = 23
    size = encode_video(file_path, output_path, initial_crf)
    if size is None:
        return

    if size > max_size:
        for crf in range(20, 30):
            size = encode_video(file_path, output_path, crf)
            if size is not None and size <= max_size:
                break


def main():
    parser = argparse.ArgumentParser(description='Compress videos to under a specified size.')
    parser.add_argument('input_dir', help='Directory containing video files')
    parser.add_argument('--output-dir', '-o', default='compressed', help='Output directory (default: compressed)')
    parser.add_argument('--max-size', '-s', type=int, default=10, help='Maximum file size in MB (default: 10)')
    parser.add_argument('--workers', '-w', type=int, default=4, help='Number of parallel workers (default: 4)')
    args = parser.parse_args()

    max_size_bytes = args.max_size * 1024 * 1024

    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        futures = {
            executor.submit(process_file, os.path.join(args.input_dir, f), max_size_bytes, args.output_dir): f
            for f in os.listdir(args.input_dir)
        }
        for future in as_completed(futures):
            future.result()

    print("Compression complete.")


if __name__ == '__main__':
    main()