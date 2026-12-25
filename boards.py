import argparse
import csv
from pathlib import Path
import opentimelineio as otio


def convert(source, target):
    track = otio.schema.Track(name="Boards", kind=otio.schema.TrackKind.Video)
    timeline = otio.schema.Timeline(name=target.stem)
    timeline.tracks.append(track)
    expected = {}
    with source.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            name = row["shot_id"].strip()
            frames = int(row["duration_s"]) * 24
            if not name or name in expected or frames <= 0:
                raise ValueError(f"Check shot ID and duration at {name!r}")
            expected[name] = frames
            span = otio.opentime.TimeRange(
                otio.opentime.RationalTime(0, 24), otio.opentime.RationalTime(frames, 24)
            )
            track.append(otio.schema.Clip(name=name, source_range=span, metadata=row))
    if not expected:
        raise ValueError("No shots")
    with target.open("x", encoding="utf-8", newline="\n") as output:
        output.write(otio.adapters.write_to_string(timeline, adapter_name="otio_json"))
    result = otio.adapters.read_from_file(str(target))
    actual = [(clip.name, clip.duration().value) for clip in result.find_clips()]
    if actual != list(expected.items()) or result.duration().to_frames() != sum(expected.values()):
        raise ValueError("Timeline verification failed")
    print(target, len(actual), "shots", result.duration().to_frames(), "frames")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert a storyboard CSV to a 24 fps timeline")
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.suffix != ".otio":
        parser.error("Use an .otio output path")
    convert(args.source, args.output)
