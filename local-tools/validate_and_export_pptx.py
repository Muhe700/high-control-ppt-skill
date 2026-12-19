"""Validate a PPTX in real Microsoft PowerPoint via COM (size, transitions, timeline clicks, notes) and optionally export slide PNGs + contact sheets."""
import argparse
import os
import time
import win32com.client
from PIL import Image, ImageDraw


def main():
    ap = argparse.ArgumentParser(description="Validate PPTX in PowerPoint via COM and export slide PNGs / contact sheets.")
    ap.add_argument("--pptx", required=True, help="Absolute path to .pptx file")
    ap.add_argument("--out-dir", help="Optional folder to export P01.png..PN.png")
    ap.add_argument("--width", type=int, default=1280, help="Export PNG width (default 1280)")
    ap.add_argument("--height", type=int, default=720, help="Export PNG height (default 720)")
    ap.add_argument("--grids", action="store_true", help="Also build 3x3 contact sheets (grid_1.jpg, ...)")
    ap.add_argument("--keep-open", action="store_true", help="Leave presentation open in PowerPoint after validation")
    args = ap.parse_args()

    pptx_abs = os.path.abspath(args.pptx)
    try:
        app = win32com.client.GetActiveObject("PowerPoint.Application")
        print("Attached to active PowerPoint instance.")
    except Exception:
        app = win32com.client.Dispatch("PowerPoint.Application")
        app.Visible = True
        print("Launched PowerPoint instance.")

    for i in range(app.Presentations.Count, 0, -1):
        p = app.Presentations(i)
        try:
            if os.path.abspath(p.FullName).lower() == pptx_abs.lower():
                p.Close()
                time.sleep(0.3)
        except Exception:
            pass

    t0 = time.time()
    pres = app.Presentations.Open(pptx_abs, ReadOnly=False, Untitled=False, WithWindow=True)
    dt = time.time() - t0
    w_pt, h_pt = pres.PageSetup.SlideWidth, pres.PageSetup.SlideHeight
    n_slides = pres.Slides.Count
    print(f"Opened in {dt:.2f}s | {pres.Name} | ReadOnly={pres.ReadOnly} | "
          f"Size={w_pt:.1f}x{h_pt:.1f} pt ({w_pt/72:.3f}x{h_pt/72:.3f} in) | Slides={n_slides}")

    total_clicks = 0
    notes_present = 0
    for idx in range(1, n_slides + 1):
        sl = pres.Slides(idx)
        trans = sl.SlideShowTransition.EntryEffect
        seq = sl.TimeLine.MainSequence
        clicks = sum(1 for k in range(1, seq.Count + 1) if seq(k).Timing.TriggerType == 1)
        with_p = sum(1 for k in range(1, seq.Count + 1) if seq(k).Timing.TriggerType == 2)
        effs = sorted({seq(k).EffectType for k in range(1, seq.Count + 1)})
        total_clicks += clicks
        nlen = 0
        try:
            nlen = len(sl.NotesPage.Shapes.Placeholders(2).TextFrame.TextRange.Text.strip())
            if nlen > 0:
                notes_present += 1
        except Exception:
            pass
        print(f"  P{idx:02d} | trans={trans} | seq={seq.Count:2d} (clicks={clicks}, with={with_p:2d}) | eff={effs} | notes={nlen:3d}c")
    print(f"Summary: total_clicks={total_clicks}, slides_with_notes={notes_present}/{n_slides}")

    if args.out_dir:
        os.makedirs(args.out_dir, exist_ok=True)
        for idx in range(1, n_slides + 1):
            fp = os.path.join(args.out_dir, f"P{idx:02d}.png")
            pres.Slides(idx).Export(fp, "PNG", args.width, args.height)
        print(f"Exported {n_slides} PNGs to {args.out_dir}")

        if args.grids:
            tw, th, cols, rows, pad = 640, 360, 3, 3, 12
            for gnum, start in enumerate(range(1, n_slides + 1, 9), 1):
                batch = list(range(start, min(start + 9, n_slides + 1)))
                canvas = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * th + (rows + 1) * pad), (240, 240, 245))
                draw = ImageDraw.Draw(canvas)
                for pos, sidx in enumerate(batch):
                    r, c = divmod(pos, cols)
                    img = Image.open(os.path.join(args.out_dir, f"P{sidx:02d}.png")).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
                    x0, y0 = pad + c * (tw + pad), pad + r * (th + pad)
                    canvas.paste(img, (x0, y0))
                    draw.rectangle([x0, y0, x0 + 62, y0 + 24], fill=(20, 30, 45))
                    draw.text((x0 + 8, y0 + 5), f"P{sidx:02d}", fill=(255, 255, 255))
                out_g = os.path.join(args.out_dir, f"grid_{gnum}.jpg")
                canvas.save(out_g, quality=92)
                print(f"Saved contact sheet: {out_g}")

    if not args.keep_open:
        pres.Close()


if __name__ == "__main__":
    main()
