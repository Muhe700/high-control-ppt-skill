"""Inspect a PPTX template's XML specs: real slide size, masters/layouts, theme, colors, fonts, media, and embedded font bloat."""
import argparse
import os
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter
from pptx import Presentation

NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "p": "http://schemas.openxmlformats.org/presentationml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
}


def inspect_template(path: str) -> str:
    lines = []
    log = lines.append

    prs = Presentation(path)
    file_mb = os.path.getsize(path) / (1024 * 1024)
    log(f"FILE: {path} ({file_mb:.2f} MB)")
    log(f"SLIDE SIZE (cm): {prs.slide_width.cm:.2f} x {prs.slide_height.cm:.2f}")
    log(f"SLIDE SIZE (in): {prs.slide_width.inches:.3f} x {prs.slide_height.inches:.3f}")
    log(f"SLIDE RATIO: {prs.slide_width / prs.slide_height:.4f}")
    log(f"SLIDE COUNT: {len(prs.slides)}")
    log(f"MASTER COUNT: {len(prs.slide_masters)}")

    for mi, m in enumerate(prs.slide_masters):
        log(f"\n=== Master {mi}: {len(m.slide_layouts)} layouts (shapes={len(m.shapes)}) ===")
        for sh in m.shapes:
            log(f"  [Master shape] type={sh.shape_type} name={sh.name!r} "
                f"pos=({sh.left.inches:.2f},{sh.top.inches:.2f},{sh.width.inches:.2f},{sh.height.inches:.2f})")
        for li, l in enumerate(m.slide_layouts):
            phs = [(p.placeholder_format.idx, str(p.placeholder_format.type), p.name) for p in l.placeholders]
            log(f"  Layout {li}: {l.name!r} shapes={len(l.shapes)} placeholders={phs}")

    with zipfile.ZipFile(path) as z:
        fonts_bytes = sum(i.file_size for i in z.infolist() if i.filename.startswith("ppt/fonts/"))
        font_files = [i.filename for i in z.infolist() if i.filename.startswith("ppt/fonts/")]
        log(f"\n=== EMBEDDED FONTS: {len(font_files)} files, {fonts_bytes / (1024 * 1024):.2f} MB ===")
        for fn in sorted(font_files):
            log(f"  {fn}: {z.getinfo(fn).file_size} bytes")

        themes = [n for n in z.namelist() if n.startswith("ppt/theme/") and n.endswith(".xml")]
        log("\n=== THEME ===")
        for t in themes:
            log(f"Theme: {t}")
            root = ET.fromstring(z.read(t))
            cs = root.find(".//a:clrScheme", NS)
            if cs is not None:
                log(f"  clrScheme: {cs.attrib.get('name')}")
                for ch in cs:
                    tag = ch.tag.split("}")[-1]
                    srgb = ch.find("a:srgbClr", NS)
                    sysclr = ch.find("a:sysClr", NS)
                    val = srgb.attrib.get("val") if srgb is not None else (
                        sysclr.attrib.get("lastClr") if sysclr is not None else ""
                    )
                    log(f"    {tag}: #{val}")
            fs = root.find(".//a:fontScheme", NS)
            if fs is not None:
                log(f"  fontScheme: {fs.attrib.get('name')}")
                for ftype in ("majorFont", "minorFont"):
                    fn = fs.find(f"a:{ftype}", NS)
                    if fn is not None:
                        lat = fn.find("a:latin", NS)
                        ea = fn.find("a:ea", NS)
                        hans = [e.attrib.get("typeface") for e in fn.findall("a:font", NS) if e.attrib.get("script") == "Hans"]
                        log(f"    {ftype}: latin={lat.attrib.get('typeface') if lat is not None else None}, "
                            f"ea={ea.attrib.get('typeface') if ea is not None else None}, Hans={hans}")

        log("\n=== MEDIA ===")
        media = sorted(n for n in z.namelist() if n.startswith("ppt/media/"))
        log(f"Total media files: {len(media)}")
        for m in media:
            log(f"  {m}: {z.getinfo(m).file_size} bytes")

        color_counter, font_counter, size_counter = Counter(), Counter(), Counter()
        for name in z.namelist():
            if name.startswith(("ppt/slides/slide", "ppt/slideLayouts/", "ppt/slideMasters/")) and name.endswith(".xml"):
                root = ET.fromstring(z.read(name))
                for el in root.findall(".//a:srgbClr", NS):
                    color_counter[el.attrib.get("val", "").upper()] += 1
                for tag in ("latin", "ea"):
                    for el in root.findall(f".//a:{tag}", NS):
                        tf = el.attrib.get("typeface", "")
                        if tf:
                            font_counter[tf] += 1
                for el in root.findall(".//a:rPr", NS):
                    sz = el.attrib.get("sz")
                    if sz:
                        size_counter[round(int(sz) / 100, 1)] += 1

        log("\n=== TOP COLORS (srgbClr) ===")
        for c, n in color_counter.most_common(30):
            log(f"  #{c}: {n}")
        log("\n=== TOP FONTS ===")
        for f, n in font_counter.most_common(30):
            log(f"  {f}: {n}")
        log("\n=== TOP FONT SIZES (pt) ===")
        for s, n in size_counter.most_common(25):
            log(f"  {s}pt: {n}")

    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="Inspect a PPTX template's XML dimensions, theme, fonts, and media.")
    ap.add_argument("--pptx", required=True, help="Path to template .pptx file")
    ap.add_argument("--out", help="Optional output text file path")
    args = ap.parse_args()
    report = inspect_template(args.pptx)
    if args.out:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(report + "\n")
        print(f"Saved template report to {args.out}")
    else:
        print(report)


if __name__ == "__main__":
    main()
