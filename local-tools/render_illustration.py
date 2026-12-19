#!/usr/bin/env python3
"""Render HTML-embedded SVG schematics or mixed-media figures cleanly to 2x Retina PNG (and optional SVG)."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from playwright.sync_api import sync_playwright


def _parse_dimensions(html_text: str) -> tuple[int, int]:
    """Extract target width and height from primary SVG attributes, viewBox, or body CSS."""
    w_match = re.search(r'<svg[^>]*\bwidth=["\'](\d+(?:\.\d+)?)(?:px)?["\']', html_text)
    h_match = re.search(r'<svg[^>]*\bheight=["\'](\d+(?:\.\d+)?)(?:px)?["\']', html_text)
    if w_match and h_match:
        return int(float(w_match.group(1))), int(float(h_match.group(1)))

    vb_match = re.search(
        r'<svg[^>]*\bviewBox=["\'][\d.\-]+\s+[\d.\-]+\s+(\d+(?:\.\d+)?)\s+(\d+(?:\.\d+)?)["\']',
        html_text,
    )
    if vb_match:
        return int(float(vb_match.group(1))), int(float(vb_match.group(2)))

    css_w = re.search(r'\bwidth\s*:\s*(\d+)px', html_text)
    css_h = re.search(r'\bheight\s*:\s*(\d+)px', html_text)
    if css_w and css_h:
        return int(css_w.group(1)), int(css_h.group(1))

    return 1280, 520


def render_illustration(
    html_path: Path,
    png_out: Path,
    svg_out: Path | None = None,
    selector: str = "#canvas",
    scale: float = 2.0,
) -> None:
    """Screenshot target element at target DPR and optionally export clean standalone SVG."""
    html_path = html_path.resolve()
    png_out = png_out.resolve()
    png_out.parent.mkdir(parents=True, exist_ok=True)

    html_text = html_path.read_text(encoding="utf-8")
    width, height = _parse_dimensions(html_text)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(
            viewport={"width": width, "height": height},
            device_scale_factor=scale,
        )
        page.goto(html_path.as_uri(), wait_until="networkidle")

        locator = page.locator(selector)
        if locator.count() == 0:
            browser.close()
            raise ValueError(f"Selector '{selector}' not found in {html_path}")

        locator.first.screenshot(path=str(png_out))

        if svg_out is not None:
            tag_name = locator.first.evaluate("el => el.tagName.toLowerCase()")
            if tag_name != "svg":
                browser.close()
                raise ValueError(f"--svg-out requires selector '{selector}' to be an <svg> element (found <{tag_name}>)")
            svg_out = svg_out.resolve()
            svg_out.parent.mkdir(parents=True, exist_ok=True)
            outer_svg = locator.first.evaluate("el => el.outerHTML")
            if 'xmlns="' not in outer_svg:
                outer_svg = outer_svg.replace("<svg", '<svg xmlns="http://www.w3.org/2000/svg"', 1)
            svg_out.write_text('<?xml version="1.0" encoding="UTF-8"?>\n' + outer_svg, encoding="utf-8")

        browser.close()

    print(
        f"Rendered PNG: {png_out} "
        f"({int(width * scale)}x{int(height * scale)} px, {png_out.stat().st_size} bytes)"
    )
    if svg_out is not None:
        print(f"Exported SVG: {svg_out} ({svg_out.stat().st_size} bytes)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Render PPT HTML/SVG illustration to high-DPI PNG (and optional SVG).")
    parser.add_argument("--html", required=True, type=Path, help="Input HTML file.")
    parser.add_argument("--out", required=True, type=Path, help="Output PNG file path.")
    parser.add_argument("--svg-out", type=Path, default=None, help="Optional standalone .svg export path.")
    parser.add_argument("--selector", default="#canvas", help="CSS selector for root element (default: #canvas).")
    parser.add_argument("--scale", type=float, default=2.0, help="Device scale factor (default: 2.0).")
    args = parser.parse_args()

    render_illustration(
        html_path=args.html,
        png_out=args.out,
        svg_out=args.svg_out,
        selector=args.selector,
        scale=args.scale,
    )


if __name__ == "__main__":
    main()
