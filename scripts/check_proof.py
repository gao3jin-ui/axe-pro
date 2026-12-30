#!/usr/bin/env python3
"""Read-only PNG checks. Boxes are [left, top, right, bottom), in pixels."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

try:
    from PIL import Image, ImageChops
except ImportError:
    print('{"status":"unavailable","error":"Pillow required"}')
    sys.exit(2)


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)


def dimensions(value):
    if not re.fullmatch(r"[1-9][0-9]*[xX][1-9][0-9]*", value):
        raise ValueError
    return list(map(int, value.lower().split("x")))


def rectangle(value):
    x, y, w, h = map(int, value.split(","))
    if min(x, y) < 0 or min(w, h) <= 0:
        raise ValueError
    return x, y, x + w, y + h


def read_png(path):
    with path.open("rb") as stream, Image.open(stream, formats=["PNG"]) as img:
        if getattr(img, "n_frames", 1) != 1:
            raise ValueError("expected single-frame PNG")
        stream.seek(24)  # IHDR bit depth. Pillow reduces 16-bit RGB to 8-bit.
        if stream.read(1) == b"\x10":
            raise ValueError("16-bit PNG cannot be compared exactly")
        return img.convert("RGBA")


def difference(before, final, edits):
    channels = ImageChops.difference(before, final).split()
    # Include every channel, even RGB differences between transparent pixels.
    delta = channels[0]
    for channel in channels[1:]:
        delta = ImageChops.lighter(delta, channel)
    allowed = Image.new("L", final.size)
    for box in edits:
        if box[2] > final.width or box[3] > final.height:
            raise ValueError("edit rectangle outside image")
        allowed.paste(255, box)

    def stats(mask):
        return {"pixels": sum(mask.histogram()[1:]), "bbox": mask.getbbox()}

    return (stats(ImageChops.darker(delta, allowed)),
            stats(ImageChops.subtract(delta, allowed)))


def qr_check(source_path, final_path, final):
    source = read_png(source_path)
    try:
        import zxingcpp
    except (ImportError, OSError):
        result = subprocess.run(
            ["swift", str(Path(__file__).with_name("qr.swift")),
             str(source_path.resolve()), str(final_path.resolve())],
            capture_output=True, timeout=45, check=True)
        return dict(backend="CoreImage", **json.loads(result.stdout))

    def codes(img):
        # Decode visible pixels over white, never the hidden RGB of clear pixels.
        white = Image.new("RGB", img.size, "white")
        white.paste(img, mask=img.getchannel("A"))
        return {code.bytes for code in zxingcpp.read_barcodes(
            white, formats=zxingcpp.BarcodeFormat.QRCode) if code.valid}

    expected, found = codes(source), codes(final)
    return dict(backend="zxingcpp", source_count=len(expected), final_count=len(found),
                match=bool(expected) and expected <= found)


def main(report):
    parser = Parser(description=__doc__)
    parser.add_argument("final", type=Path)
    parser.add_argument("--size", type=dimensions, metavar="WxH")
    parser.add_argument("--before", type=Path)
    parser.add_argument("--edit", type=rectangle, action="append", metavar="X,Y,W,H")
    parser.add_argument("--qr-source", type=Path)
    args = parser.parse_args()
    if bool(args.before) != bool(args.edit):
        parser.error("use --before and --edit together")

    final = read_png(args.final)
    report["size"] = list(final.size)
    ok = True
    if args.size:
        report["size_match"] = report["size"] == args.size
        ok &= report["size_match"]
    if args.before:
        before = read_png(args.before)
        report["before_size"] = list(before.size)
        if before.size != final.size:
            report["diff"] = "size mismatch"
            ok = False
        else:
            inside, outside = difference(before, final, args.edit)
            report.update(inside=inside, outside=outside)
            ok &= outside["pixels"] == 0
    if args.qr_source:
        try:
            report["qr"] = qr_check(args.qr_source, args.final, final)
        except Exception:
            # Decoder errors may include private content.
            raise ValueError("QR check unavailable: verify PNG and decoder") from None
        ok &= report["qr"]["match"]
    return 0 if ok else 1


if __name__ == "__main__":
    result = {}
    try:
        status = main(result)
    except Exception as exc:
        result["error"] = str(exc)
        status = 2
    result["status"] = ("pass", "fail", "unavailable")[status]
    print(json.dumps(result, ensure_ascii=False, separators=(",", ":")))
    sys.exit(status)
