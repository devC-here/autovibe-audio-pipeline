#!/usr/bin/env python3
import os
import sys
import json
import argparse
from tqdm import tqdm
from autovibe import AutoVibePipeline, AudioAnalyzer

SUPPORTED_EXTENSIONS = ('.mp3', '.wav', '.flac', '.m4a', '.ogg')

def main():
    parser = argparse.ArgumentParser(
        description="AutoVibe: Automated audio analysis and DSP vibe transformation engine."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-i", "--input", help="Path to a single audio file")
    group.add_argument("-b", "--batch", help="Path to a directory containing audio files")

    parser.add_argument("-o", "--output", default="output", help="Directory where rendered audio files will be saved")
    parser.add_argument("-v", "--vibe", choices=["LOFI", "SLOWED_REVERB", "BASS_BOOST"], help="Force a specific vibe instead of auto-detection")
    parser.add_argument("--analyze-only", action="store_true", help="Only run acoustic analysis and output report without rendering audio")
    parser.add_argument("--report", default="stats_report.json", help="Path to save JSON analysis metrics")

    args = parser.parse_args()

    pipeline = AutoVibePipeline(output_dir=args.output)
    analyzer = AudioAnalyzer()
    reports = []

    # Single file mode
    if args.input:
        if not os.path.isfile(args.input):
            print(f"❌ File not found: {args.input}")
            sys.exit(1)

        print(f"🎵 Analyzing: {os.path.basename(args.input)}")
        stats = analyzer.analyze(args.input)
        reports.append(stats.to_dict())

        print(f"   ├─ Tempo: {stats.tempo_bpm} BPM")
        print(f"   ├─ Brightness: {stats.brightness_hz} Hz")
        print(f"   ├─ RMS Energy: {stats.avg_loudness_rms}")
        print(f"   └─ Recommended Vibe: {pipeline.determine_vibe(stats)}")

        if not args.analyze_only:
            out_file, vibe, _ = pipeline.process_track(args.input, forced_vibe=args.vibe)
            print(f"✨ Successfully rendered [{vibe}]: {out_file}")

    # Batch directory mode
    elif args.batch:
        if not os.path.isdir(args.batch):
            print(f"❌ Directory not found: {args.batch}")
            sys.exit(1)

        files = [f for f in os.listdir(args.batch) if f.lower().endswith(SUPPORTED_EXTENSIONS)]
        if not files:
            print(f"📂 No supported audio files found in: {args.batch}")
            sys.exit(0)

        print(f"🚀 Processing batch of {len(files)} tracks...")
        pbar = tqdm(files, unit="file", colour="green")

        for filename in pbar:
            full_path = os.path.join(args.batch, filename)
            pbar.set_description(f"Processing: {filename[:25]}")
            try:
                if args.analyze_only:
                    stats = analyzer.analyze(full_path)
                    reports.append(stats.to_dict())
                else:
                    out_file, vibe, stats = pipeline.process_track(full_path, forced_vibe=args.vibe)
                    reports.append(stats.to_dict())
            except Exception as exc:
                tqdm.write(f"❌ Error processing {filename}: {exc}")

        print(f"\n🎉 Finished batch processing {len(reports)}/{len(files)} tracks!")

    # Save metrics report
    if reports:
        with open(args.report, "w", encoding="utf-8") as f:
            json.dump(reports, f, indent=2)
        print(f"📊 Acoustic report exported to: {args.report}")

if __name__ == "__main__":
    main()
