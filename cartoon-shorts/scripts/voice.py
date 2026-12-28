#!/usr/bin/env python3
"""Shorten the pauses in a narration without changing the speed of the speech."""
import argparse, re, subprocess, sys

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("take"); p.add_argument("out", help="a .wav file")
    p.add_argument("--max", type=float, default=0.3, help="pauses longer than this are shortened")
    p.add_argument("--to", type=float, default=0.22, help="length they become")
    p.add_argument("--noise", default="-38dB", help="what counts as silence")
    p.add_argument("--keep", type=float, action="append", default=[], help="a second inside a pause to leave as it is")
    a = p.parse_args()
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.take, "-af", f"silencedetect=noise={a.noise}:d=0.1", "-f", "null", "-"], capture_output=True, text=True)
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", r.stderr)
    if r.returncode or not m:
        sys.exit("Could not read the sound file:\n" + r.stderr[-800:])
    total = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    ends += [total] * (len(starts) - len(ends))
    cuts = []
    for s, e in zip(starts, ends):
        if s <= 0.01:                      # lead-in
            cuts.append((0, max(0, e - 0.05)))
        elif e >= total - 0.05:            # tail
            cuts.append((min(total, s + 0.25), total))
        elif e - s > a.max and not any(s <= k <= e for k in a.keep):
            cuts.append((s + a.to / 2, e - a.to / 2))
    parts, at = [], 0.0
    for s, e in cuts:
        if s - at > 0.001:
            parts.append((at, s))
        at = max(at, e)
    if total - at > 0.001:
        parts.append((at, total))
    if not parts:
        sys.exit("The file is silent.")
    graph = "".join(f"[0:a]atrim={s:.4f}:{e:.4f},asetpts=PTS-STARTPTS[a{i}];" for i, (s, e) in enumerate(parts))
    graph += "".join(f"[a{i}]" for i in range(len(parts))) + f"concat=n={len(parts)}:v=0:a=1[o]"
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.take, "-filter_complex", graph, "-map", "[o]", a.out], capture_output=True, text=True)
    if r.returncode:
        sys.exit("Could not write the file:\n" + r.stderr[-800:])
    new = sum(e - s for s, e in parts)
    print(f"{total:.2f} s -> {new:.2f} s ({total - new:.2f} s of silence removed, {len(cuts)} places). Speech speed unchanged.")

if __name__ == "__main__":
    main()
