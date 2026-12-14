#!/usr/bin/env python3
"""Cut the landing page's feature clips from the demo recordings.

Reads _data/features.json. Each feature has a "cut" block that says where its
clip comes from:

    "cut": {
      "beats":  [{"beat": "T2.ask", "start": 6.5, "end": null, "speed": 1}],
      "v4":     [[141.833, 152.533]],        # seconds in the older full cut
      "still":  {"scene": "s3", "beat": "R2.upstream"},
      "poster_at": 0.6,                      # fraction (<=1) or seconds into the clip
      "max_s": 15                            # longer beat cuts are sped up to fit
    }

Order of preference for every feature:
  1. polished beat clips: every beat in "beats" is found in a --beats folder
     (files named NN-<beat>.mp4, accepted in that folder's manifest.json);
  2. the clip already in clips/ (kept unless --redo-v4);
  3. the older full cut (--v4 FILE) at the "v4" times;
  4. no clip: the poster is made from the polished still (--stills DIR).

Usage (paths are local and never written to the manifest):

    python3 tools/make_clips.py --beats REC/s1/beats --beats REC/s2/beats \
        --beats REC/s3/beats --v4 "FINAL/CRAFT demo v4.mp4" --stills VIEWS_CHECK
    python3 tools/make_clips.py --beats REC/s2/beats --only skills --dry-run

Encoding: H.264 yuv420p, 1280 px wide, 30 fps, no audio, CRF 26, faststart.
Posters: JPEG 1280 px, quality 85.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIDTH = 1280
CRF = 26
FPS = 30
MAX_BYTES = 3 * 1024 * 1024


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("command failed: %s\n%s" % (" ".join(cmd[:6]), r.stderr[-1500:]))
    return r.stdout


def duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "csv=p=0", path])
    return float(out.strip())


def index_beats(folders):
    """Map beat id -> clip path for accepted beats in the given folders."""
    found = {}
    for folder in folders:
        if not os.path.isdir(folder):
            continue
        accepted = None
        man = os.path.join(folder, "manifest.json")
        if os.path.exists(man):
            with open(man) as f:
                data = json.load(f)
            accepted = {b["beat"] for b in data.get("beats", [])
                        if b.get("status", "accepted") == "accepted"}
        for name in sorted(os.listdir(folder)):
            m = re.match(r"^\d+-(.+)\.mp4$", name)
            if not m:
                continue
            beat = m.group(1)
            if accepted is not None and beat not in accepted:
                continue
            found[beat] = os.path.join(folder, name)
    return found


def find_still(stills_dirs, scene, beat):
    for d in stills_dirs:
        folder = os.path.join(d, scene)
        if not os.path.isdir(folder):
            continue
        for name in sorted(os.listdir(folder)):
            if re.match(r"^\d+-%s\.png$" % re.escape(beat), name):
                return os.path.join(folder, name)
    return None


def encode(segments, out_path, crf=CRF):
    """segments: list of (path, start, end, speed). Writes one silent H.264 clip."""
    args = ["ffmpeg", "-v", "error", "-y"]
    filters = []
    for i, (path, start, end, speed) in enumerate(segments):
        args += ["-ss", "%.3f" % start, "-to", "%.3f" % end, "-i", path]
        filters.append(
            "[%d:v]setpts=(PTS-STARTPTS)/%s,fps=%d,scale=%d:-2:flags=lanczos,"
            "setsar=1,format=yuv420p[v%d]" % (i, speed, FPS, WIDTH, i))
    chain = ";".join(filters)
    chain += ";" + "".join("[v%d]" % i for i in range(len(segments)))
    chain += "concat=n=%d:v=1:a=0[out]" % len(segments)
    args += ["-filter_complex", chain, "-map", "[out]", "-an",
             "-c:v", "libx264", "-preset", "slow", "-crf", str(crf),
             "-pix_fmt", "yuv420p", "-profile:v", "high",
             "-movflags", "+faststart", out_path]
    run(args)


def poster_from_clip(clip, at, out_jpg):
    d = duration(clip)
    t = at * d if at <= 1 else min(at, d - 0.05)
    with tempfile.TemporaryDirectory() as tmp:
        png = os.path.join(tmp, "f.png")
        run(["ffmpeg", "-v", "error", "-y", "-ss", "%.3f" % t, "-i", clip,
             "-frames:v", "1", png])
        save_jpeg(png, out_jpg)


def save_jpeg(src, out_jpg):
    from PIL import Image
    im = Image.open(src).convert("RGB")
    if im.width != WIDTH:
        im = im.resize((WIDTH, round(im.height * WIDTH / im.width / 2) * 2),
                       Image.LANCZOS)
    im.save(out_jpg, "JPEG", quality=85, optimize=True, progressive=True)


def fmt_range(start, end):
    return "%.1f-%.1f s" % (start, end)


def plan_from_beats(cut, beats):
    segs, desc = [], []
    for b in cut.get("beats", []):
        path = beats.get(b["beat"])
        if not path:
            return None, None
        d = duration(path)
        start = b.get("start") or 0.0
        end = b.get("end") or d
        end = min(end, d)
        segs.append((path, start, end, b.get("speed", 1)))
        sp = " at %sx" % b["speed"] if b.get("speed", 1) != 1 else ""
        desc.append("%s %s%s" % (b["beat"], fmt_range(start, end), sp))
    if not segs:
        return None, None
    segs, note = fit(segs, cut.get("max_s", 15))
    return segs, "polished beat clips: " + ", ".join(desc) + note


def fit(segs, max_s):
    """Speed the whole clip up evenly when it runs longer than max_s seconds."""
    total = sum((e - s) / sp for _, s, e, sp in segs)
    if total <= max_s:
        return segs, ""
    k = total / max_s
    return [(p, s, e, round(sp * k, 3)) for p, s, e, sp in segs], " (sped up %.2fx to fit %g s)" % (k, max_s)


def plan_from_v4(cut, v4):
    rng = cut.get("v4")
    if not rng or not v4:
        return None, None
    segs = [(v4, a, b, 1) for a, b in rng]
    return segs, "older demo v4 cut: " + ", ".join(fmt_range(a, b) for a, b in rng)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--beats", action="append", default=[],
                    help="a folder of NN-<beat>.mp4 clips (repeatable)")
    ap.add_argument("--v4", help="the older full demo cut, for features with no beat clip yet")
    ap.add_argument("--stills", action="append", default=[],
                    help="folder holding s1/ s2/ s3/ NN-<beat>.png stills (repeatable)")
    ap.add_argument("--manifest", default=os.path.join(ROOT, "_data", "features.json"))
    ap.add_argument("--clips", default=os.path.join(ROOT, "clips"))
    ap.add_argument("--only", action="append", help="feature id(s) to process")
    ap.add_argument("--redo-v4", action="store_true",
                    help="re-cut features from --v4 even if a clip already exists")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    with open(a.manifest) as f:
        manifest = json.load(f)
    beats = index_beats(a.beats)
    os.makedirs(a.clips, exist_ok=True)
    rel = os.path.relpath(a.clips, os.path.dirname(os.path.dirname(a.manifest)))

    for feat in manifest["features"]:
        fid = feat["id"]
        if a.only and fid not in a.only:
            continue
        cut = feat.get("cut", {})
        mp4 = os.path.join(a.clips, fid + ".mp4")
        jpg = os.path.join(a.clips, fid + ".jpg")
        segs, source = plan_from_beats(cut, beats)
        if segs is None and os.path.exists(mp4) and not a.redo_v4 and feat.get("clip"):
            print("%-22s keep   %s" % (fid, feat.get("source", "")))
            continue
        if segs is None:
            segs, source = plan_from_v4(cut, a.v4)
        if segs is None:
            still = cut.get("still")
            path = still and find_still(a.stills, still["scene"], still["beat"])
            if path:
                print("%-22s still  %s %s" % (fid, still["scene"], still["beat"]))
                if not a.dry_run:
                    save_jpeg(path, jpg)
                    if os.path.exists(mp4):
                        os.remove(mp4)
                    feat["clip"] = None
                    feat["poster"] = rel + "/" + fid + ".jpg"
                    feat["source"] = "polished still %s %s; clip pending" % (
                        still["scene"], still["beat"])
            elif os.path.exists(jpg):
                print("%-22s keep   (poster only)" % fid)
            else:
                print("%-22s MISSING no beat clip, v4 range or still" % fid)
            continue
        print("%-22s cut    %s" % (fid, source))
        if a.dry_run:
            continue
        encode(segs, mp4)
        crf = CRF
        while os.path.getsize(mp4) > MAX_BYTES and crf < 34:
            crf += 2
            encode(segs, mp4, crf)
        poster_from_clip(mp4, cut.get("poster_at", 0.6), jpg)
        feat["clip"] = rel + "/" + fid + ".mp4"
        feat["poster"] = rel + "/" + fid + ".jpg"
        feat["source"] = source
        print("%-22s        %.1f s, %.2f MB (crf %d)" % (
            fid, duration(mp4), os.path.getsize(mp4) / 1e6, crf))

    if not a.dry_run:
        with open(a.manifest, "w") as f:
            json.dump(manifest, f, indent=2, ensure_ascii=False)
            f.write("\n")


if __name__ == "__main__":
    main()
