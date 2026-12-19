"""Audit placed images in a built PPTX for aspect ratio, safe-area fill, effective DPI, and optional HTML CSS->pt projected legibility."""
import argparse
import os
import re
from pptx import Presentation


def main():
    ap = argparse.ArgumentParser(description="Audit PPTX image dimensions, fill rate, DPI, and HTML-source projected font sizes.")
    ap.add_argument("--pptx", required=True, help="Path to built .pptx file")
    ap.add_argument("--safe-w", type=float, default=11.99, help="Content safe area width in inches (default 11.99 for 13.333x7.5)")
    ap.add_argument("--safe-h", type=float, default=4.72, help="Content safe area height in inches (default 4.72 for 13.333x7.5)")
    ap.add_argument("--html-dir", help="Optional directory containing illustration HTML files to check projected pt sizes")
    args = ap.parse_args()

    prs = Presentation(args.pptx)
    sw, sh = prs.slide_width.inches, prs.slide_height.inches
    print(f"PPTX: {args.pptx} | Canvas: {sw:.3f} x {sh:.3f} in | Safe Zone: {args.safe_w:.2f} x {args.safe_h:.2f} in")

    print("\n=== 1. IMAGE ASPECT RATIO, FILL RATE & EFFECTIVE DPI ===")
    for si, slide in enumerate(prs.slides, 1):
        idx = 0
        for shp in slide.shapes:
            if shp.shape_type == 13:  # PICTURE
                w, h = shp.width.inches, shp.height.inches
                # Skip full-bleed backgrounds, top banners, bottom decorative waves
                if (w >= sw * 0.96 and h >= sh * 0.92) or (w >= sw * 0.96 and h <= sh * 0.16):
                    continue
                iw, ih = shp.image.size
                ratio_img = iw / ih
                ratio_box = w / h if h else 0
                distort = abs(ratio_img - ratio_box) / ratio_img * 100
                dpi = iw / w if w else 0
                w_pct = w / args.safe_w * 100
                h_pct = h / args.safe_h * 100
                warn = []
                if distort > 2.0:
                    warn.append(f"DISTORT {distort:.1f}%")
                if dpi < 150:
                    warn.append(f"LOW DPI {dpi:.0f}")
                wstr = f"  <-- {', '.join(warn)}" if warn else ""
                print(f"  P{si:02d}[{idx}]: img={iw:4d}x{ih:4d} (r={ratio_img:.2f}) -> "
                      f"placed={w:5.2f}x{h:4.2f}in | W={w_pct:3.0f}% H={h_pct:3.0f}% | DPI={dpi:4.0f}{wstr}")
                idx += 1

    if args.html_dir and os.path.isdir(args.html_dir):
        print("\n=== 2. HTML ILLUSTRATION CSS FONT DISTRIBUTION ===")
        for fn in sorted(os.listdir(args.html_dir)):
            if not fn.endswith(".html"):
                continue
            txt = open(os.path.join(args.html_dir, fn), encoding="utf-8", errors="ignore").read()
            m_w = re.search(r"(?:body|\.canvas|#canvas|\.frame)\s*\{[^}]*?width\s*:\s*(\d+)px", txt, re.S)
            logic_w = float(m_w.group(1)) if m_w else 1440.0
            # Approximate full safe-width placement in inches -> pt per CSS px
            pt_per_px = (args.safe_w / logic_w) * 72.0
            fs_vals = [float(x) for x in re.findall(r'font-size\s*[:=]\s*"?(\d+(?:\.\d+)?)(?:px)?', txt) if 5 <= float(x) <= 120]
            if not fs_vals:
                continue
            mn, mx = min(fs_vals), max(fs_vals)
            tiny = sum(1 for v in fs_vals if v * pt_per_px < 9.5)
            crit = sum(1 for v in fs_vals if v * pt_per_px < 7.5)
            print(f"  {fn:36s} | W={logic_w:5.0f}px (1px≡{pt_per_px:.2f}pt) | CSS={mn:.0f}~{mx:.0f}px | "
                  f"min≡{mn*pt_per_px:4.1f}pt | <9.5pt:{tiny}/{len(fs_vals)} <7.5pt:{crit}")


if __name__ == "__main__":
    main()
