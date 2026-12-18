#!/usr/bin/env python3
"""Nine (Os Capitis IX) Hermes Pet Spritesheet v2 Builder.

Builds an 8x9 Codex-format spritesheet (1536x1872 lossless RGBA WebP)
with 8 animation frames per state row and four visual polishes:

  1. failed  (row 5): extinguished crown candles, high-contrast curling grey
                      smoke wisp, and crisp blue-white short-circuit arcs.
  2. running (row 7): bold 4-ray cogitator starburst sparks legible at 0.65x.
  3. jumping (row 4): tightly tapered downward grav-thruster exhaust plume.
  4. review  (row 8): wide, sweeping crimson-amber auspex scan beam fan with
                      ribbed scan arcs.

Pure Pillow + Python standard library (no numpy/cv2 required).
Defaults to the bundled public cut-out (`skull-ix-bust.webp` + `rig_bust.json`),
and accepts any RGBA plate/rig via `--plate` and `--rig`.
Use `--self-test` to synthesize a placeholder servo-skull without external assets.
"""

from __future__ import annotations

import argparse
import json
import math
import shutil
import sys
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

SCRIPT_DIR = Path(__file__).resolve().parent

# Canonical Hermes / Petdex atlas geometry (agent/pet/constants.py & atlas.py)
CELL_W = 192
CELL_H = 208
COLS = 8
CODEX_STATE_ROWS: list[str] = [
    "idle",
    "running-right",
    "running-left",
    "waving",
    "jumping",
    "failed",
    "waiting",
    "running",
    "review",
]
ROWS = len(CODEX_STATE_ROWS)
ATLAS_W = COLS * CELL_W  # 1536
ATLAS_H = ROWS * CELL_H  # 1872

# Frame counts checked by upstream agent/pet/generate/atlas.py validate_atlas.
# All 8 columns are still populated in every row for smooth playback in
# Petdex, custom viewers, and future Hermes core updates.
HERMES_ROW_CHECK_COUNTS: dict[str, int] = {
    "idle": 6,
    "running-right": 8,
    "running-left": 8,
    "waving": 4,
    "jumping": 5,
    "failed": 8,
    "waiting": 6,
    "running": 6,
    "review": 6,
}

PET_SLUG = "nine"
PET_DISPLAY_NAME = "Nine (Os Capitis IX)"
PET_DESCRIPTION = (
    "Os Capitis IX — grimdark AI Data Slate servo-skull companion (v2 8-frame atlas)."
)


def _clamp(val: float, lo: float, hi: float) -> float:
    return lo if val < lo else hi if val > hi else val


def _clear_transparent_rgb(img: Image.Image) -> Image.Image:
    """Zero RGB channels on every pixel where alpha == 0 (required by validate_atlas)."""
    rgba = img.convert("RGBA")
    data = bytearray(rgba.tobytes())
    for i in range(3, len(data), 4):
        if data[i] == 0:
            data[i - 3] = 0
            data[i - 2] = 0
            data[i - 1] = 0
    return Image.frombytes("RGBA", rgba.size, bytes(data))


def _count_transparent_rgb_residue(img: Image.Image) -> int:
    data = img.convert("RGBA").tobytes()
    residue = 0
    for i in range(3, len(data), 4):
        if data[i] == 0 and (data[i - 3] or data[i - 2] or data[i - 1]):
            residue += 1
    return residue


def _build_synthetic_plate(width: int = 560, height: int = 1040) -> tuple[Image.Image, dict[str, Any]]:
    """Create a synthetic grimdark servo-skull plate for --self-test."""
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = width // 2

    scroll_pts = [
        (cx - 88, 490),
        (cx + 88, 490),
        (cx + 112, 740),
        (cx + 78, 920),
        (cx + 28, 985),
        (cx - 12, 938),
        (cx - 64, 995),
        (cx - 102, 815),
        (cx - 118, 635),
    ]
    d.polygon(scroll_pts, fill=(182, 162, 126, 255), outline=(66, 52, 38, 255))
    d.line([(cx - 80, 520), (cx - 90, 820)], fill=(128, 108, 78, 220), width=8)
    d.line([(cx + 76, 520), (cx + 88, 790)], fill=(140, 120, 88, 220), width=6)
    for row_y in range(545, 890, 26):
        w_half = 58 - int(abs(row_y - 700) * 0.05)
        d.line([(cx - w_half, row_y), (cx + w_half, row_y)], fill=(78, 54, 38, 200), width=4)

    d.rounded_rectangle(
        [cx - 58, 468, cx + 58, 524],
        radius=14,
        fill=(76, 80, 86, 255),
        outline=(36, 38, 42, 255),
        width=4,
    )
    d.rectangle([cx - 32, 514, cx + 32, 536], fill=(48, 52, 58, 255), outline=(28, 30, 34, 255), width=3)

    d.ellipse([cx + 74, 256, cx + 194, 396], fill=(154, 118, 60, 255), outline=(58, 42, 22, 255), width=5)
    d.ellipse([cx + 98, 280, cx + 170, 372], fill=(92, 68, 36, 255), outline=(198, 158, 86, 255), width=3)
    d.ellipse([cx + 124, 314, cx + 148, 340], fill=(214, 180, 108, 255))

    d.arc([cx - 210, 210, cx - 72, 420], start=110, end=270, fill=(64, 68, 72, 255), width=12)
    d.line([(cx - 148, 195), (cx - 156, 98)], fill=(120, 126, 134, 255), width=7)
    d.ellipse([cx - 166, 86, cx - 146, 106], fill=(210, 84, 52, 255))

    candles = [(cx - 58, 148, 66), (cx + 2, 132, 82), (cx + 58, 152, 62)]
    for kx, ky, kh in candles:
        d.rectangle([kx - 14, ky, kx + 14, ky + kh], fill=(224, 214, 192, 255), outline=(88, 76, 58, 255), width=3)
        d.rectangle([kx - 12, ky, kx - 5, ky + 22], fill=(242, 236, 220, 255))
        d.ellipse([kx - 5, ky - 34, kx + 5, ky + 2], fill=(255, 166, 48, 255))
        d.ellipse([kx - 3, ky - 22, kx + 3, ky - 2], fill=(255, 240, 150, 255))

    d.ellipse([cx - 134, 188, cx + 134, 422], fill=(214, 200, 174, 255), outline=(56, 48, 40, 255), width=6)
    d.arc([cx - 110, 206, cx + 110, 340], start=195, end=345, fill=(176, 140, 74, 255), width=10)
    d.line([(cx - 42, 226), (cx + 42, 226)], fill=(108, 92, 74, 255), width=4)

    d.rounded_rectangle(
        [cx - 72, 392, cx + 72, 476],
        radius=24,
        fill=(198, 184, 158, 255),
        outline=(56, 48, 40, 255),
        width=5,
    )
    for tx in range(cx - 46, cx + 52, 18):
        d.rectangle([tx - 6, 412, tx + 6, 444], fill=(238, 230, 212, 255), outline=(72, 62, 50, 255), width=2)

    d.ellipse([cx - 86, 290, cx - 22, 356], fill=(32, 26, 24, 255), outline=(92, 82, 70, 255), width=3)
    d.ellipse([cx + 12, 278, cx + 96, 366], fill=(82, 86, 92, 255), outline=(42, 44, 48, 255), width=4)
    d.ellipse([cx + 26, 292, cx + 82, 352], fill=(142, 108, 52, 255), outline=(48, 36, 18, 255), width=3)
    d.ellipse([cx + 38, 304, cx + 70, 340], fill=(230, 48, 36, 255))
    d.ellipse([cx + 46, 312, cx + 58, 326], fill=(255, 210, 180, 255))
    d.polygon([(cx, 350), (cx - 18, 384), (cx + 18, 384)], fill=(36, 30, 26, 255))
    d.ellipse([cx - 26, 560, cx + 26, 612], fill=(158, 36, 32, 255), outline=(76, 18, 16, 255), width=3)
    d.ellipse([cx - 14, 572, cx + 14, 600], outline=(218, 96, 78, 255), width=2)

    rig: dict[str, Any] = {
        "synthetic": True,
        "skull_center": [cx, 320],
        "optic": [cx + 54, 322],
        "dish": [cx + 136, 326],
        "thruster": [cx, 530],
        "jaw_y": 404,
        "scroll_y": 512,
        "candles": [
            [cx - 58, 148],
            [cx + 2, 132],
            [cx + 58, 152],
        ],
    }
    return img, rig


def _load_rig(rig_path: Path | None) -> dict[str, Any]:
    if rig_path and rig_path.is_file():
        try:
            data = json.loads(rig_path.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                return data
        except (OSError, json.JSONDecodeError) as exc:
            print(f"[warn] could not parse rig {rig_path}: {exc}", file=sys.stderr)
    return {}


def _extract_point(rig: dict[str, Any], keys: tuple[str, ...]) -> tuple[float, float] | None:
    for key in keys:
        node = rig.get(key)
        if isinstance(node, (list, tuple)) and len(node) >= 2:
            try:
                return float(node[0]), float(node[1])
            except (TypeError, ValueError):
                continue
        if isinstance(node, dict) and "x" in node and "y" in node:
            try:
                return float(node["x"]), float(node["y"])
            except (TypeError, ValueError):
                continue
    return None


def _compact_plate(
    plate: Image.Image,
    rig: dict[str, Any],
    *,
    skull_boost: float = 1.15,
) -> tuple[Image.Image, dict[str, Any]]:
    """Trim transparent margins and gently compact tall trailing scrolls so the skull pops."""
    rgba = plate.convert("RGBA")
    bbox = rgba.getbbox()
    if bbox is None:
        raise ValueError("Source plate is completely transparent.")
    left, top, right, bottom = bbox
    cropped = rgba.crop(bbox)
    cw, ch = cropped.size

    def shift_pt(pt: tuple[float, float] | None) -> tuple[float, float] | None:
        if pt is None:
            return None
        return pt[0] - left, pt[1] - top

    aspect = ch / max(1, cw)
    new_h = ch
    scroll_cut_orig = int(ch * 0.50)
    if aspect > 1.70:
        target_h = int(round(ch / skull_boost))
        keep_top = min(int(ch * 0.54), target_h - 40)
        tail_src_h = ch - keep_top
        tail_dst_h = max(40, target_h - keep_top)
        top_part = cropped.crop((0, 0, cw, keep_top))
        tail_part = cropped.crop((0, keep_top, cw, ch)).resize((cw, tail_dst_h), Image.Resampling.LANCZOS)
        compacted = Image.new("RGBA", (cw, keep_top + tail_dst_h), (0, 0, 0, 0))
        compacted.alpha_composite(top_part, (0, 0))
        compacted.alpha_composite(tail_part, (0, keep_top))
        new_h = compacted.height
        scroll_cut_orig = keep_top

        def remap_y(y: float) -> float:
            return y if y <= keep_top else keep_top + (y - keep_top) * (tail_dst_h / max(1, tail_src_h))
    else:
        compacted = cropped

        def remap_y(y: float) -> float:
            return y

    def map_rig_pt(keys: tuple[str, ...], default_frac: tuple[float, float]) -> tuple[float, float]:
        raw = shift_pt(_extract_point(rig, keys))
        if raw is not None:
            return _clamp(raw[0], 0.0, float(cw)), _clamp(remap_y(raw[1]), 0.0, float(new_h))
        return cw * default_frac[0], new_h * default_frac[1]

    raw_candles = rig.get("candles")
    candles: list[tuple[float, float]] = []
    if isinstance(raw_candles, list):
        for entry in raw_candles:
            if isinstance(entry, (list, tuple)) and len(entry) >= 2:
                candles.append((float(entry[0]) - left, remap_y(float(entry[1]) - top)))
            elif isinstance(entry, dict) and "x" in entry and "y" in entry:
                candles.append((float(entry["x"]) - left, remap_y(float(entry["y"]) - top)))
    if not candles:
        candles = [
            (cw * 0.36, new_h * 0.14),
            (cw * 0.50, new_h * 0.11),
            (cw * 0.64, new_h * 0.14),
        ]

    jaw_raw = rig.get("jaw_y")
    jaw_y = remap_y(float(jaw_raw) - top) if isinstance(jaw_raw, (int, float)) else new_h * 0.44
    scroll_raw = rig.get("scroll_y")
    scroll_y = remap_y(float(scroll_raw) - top) if isinstance(scroll_raw, (int, float)) else float(scroll_cut_orig)

    norm_rig: dict[str, Any] = {
        "width": float(cw),
        "height": float(new_h),
        "orig_size": [rgba.width, rgba.height],
        "cropped_size": [cw, ch],
        "compacted_size": [cw, new_h],
        "skull_center": map_rig_pt(("skull_center", "head", "cranium"), (0.50, 0.35)),
        "optic": map_rig_pt(("optic", "eye_r", "right_eye", "auspex"), (0.62, 0.36)),
        "dish": map_rig_pt(("dish", "vox", "speaker", "shoulder_r"), (0.80, 0.37)),
        "thruster": map_rig_pt(("thruster", "nozzle", "exhaust"), (0.50, 0.58)),
        "jaw_y": _clamp(jaw_y, new_h * 0.25, new_h * 0.85),
        "scroll_y": _clamp(scroll_y, new_h * 0.40, new_h * 0.92),
        "candles": candles,
    }
    return _clear_transparent_rgb(compacted), norm_rig


def _apply_scroll_wave_and_jaw(
    sprite: Image.Image,
    rig: dict[str, Any],
    *,
    jaw_drop_px: float = 0.0,
    scroll_amp_px: float = 0.0,
    scroll_phase: float = 0.0,
    scroll_freq: float = 2.0,
    strip_h: int = 8,
) -> Image.Image:
    """Articulate jaw drop and trailing scroll sway using pure PIL horizontal strips."""
    w, h = sprite.size
    pad_x = int(math.ceil(abs(scroll_amp_px))) + 4
    pad_y = int(math.ceil(max(0.0, jaw_drop_px))) + 4
    out = Image.new("RGBA", (w + pad_x * 2, h + pad_y), (0, 0, 0, 0))

    jaw_y = max(0, min(h - 2, int(round(rig["jaw_y"]))))
    scroll_y = max(jaw_y + 1, min(h - 1, int(round(rig["scroll_y"]))))

    upper = sprite.crop((0, 0, w, jaw_y))
    out.alpha_composite(upper, (pad_x, 0))

    if scroll_y > jaw_y:
        jaw_band = sprite.crop((0, jaw_y, w, scroll_y))
        out.alpha_composite(jaw_band, (pad_x, jaw_y + int(round(max(0.0, jaw_drop_px)))))

    y = scroll_y
    tail_len = max(1, h - scroll_y)
    while y < h:
        y2 = min(h, y + strip_h)
        t = (y - scroll_y) / tail_len
        dx = math.sin(scroll_phase - t * math.pi * scroll_freq) * scroll_amp_px * (t ** 1.2)
        dy = jaw_drop_px * 0.45 * (1.0 - t)
        band = sprite.crop((0, y, w, y2))
        out.alpha_composite(band, (pad_x + int(round(dx)), y + int(round(dy))))
        y = y2

    return out


def _dim_candles_for_failed(sprite: Image.Image, rig: dict[str, Any]) -> Image.Image:
    """Extinguish crown candle flames and leave charred wicks for failed state."""
    out = sprite.copy()
    w, h = out.size
    d = ImageDraw.Draw(out)
    scale_r = max(10, int(round(w * 0.048)))
    for cx, cy in rig["candles"]:
        top_y = max(0, int(cy - scale_r * 2.2))
        bot_y = min(h, int(cy + scale_r * 0.25))
        lx = max(0, int(cx - scale_r))
        rx = min(w, int(cx + scale_r))
        patch = out.crop((lx, top_y, rx, bot_y))
        px = patch.load()
        if px is not None:
            for py in range(patch.height):
                for pxx in range(patch.width):
                    pixel = px[pxx, py]
                    if isinstance(pixel, tuple) and len(pixel) == 4:
                        r, g, b, a = pixel
                        if a > 12 and r > 170 and g > 85 and (r - b) > 55:
                            px[pxx, py] = (0, 0, 0, 0)
        out.paste(patch, (lx, top_y))
        wx = int(round(cx))
        wy = int(round(cy))
        d.line([(wx, max(0, wy - scale_r // 2)), (wx, wy + 2)], fill=(38, 34, 34, 240), width=max(2, scale_r // 5))
    return out


def _compose_cell(
    base_sprite: Image.Image,
    rig: dict[str, Any],
    *,
    base_scale: float,
    dx: float = 0.0,
    dy: float = 0.0,
    angle_deg: float = 0.0,
    scale_x: float = 1.0,
    scale_y: float = 1.0,
    jaw_drop_px: float = 0.0,
    scroll_amp_px: float = 0.0,
    scroll_phase: float = 0.0,
    scroll_freq: float = 1.8,
    extinguish_candles: bool = False,
    dim_factor: float = 1.0,
    anchor_y_ratio: float = 0.90,
) -> tuple[Image.Image, dict[str, tuple[float, float]]]:
    """Place articulated sprite into a 192x208 cell and return transformed landmark coords."""
    src = _dim_candles_for_failed(base_sprite, rig) if extinguish_candles else base_sprite
    if dim_factor != 1.0:
        r, g, b, a = src.split()
        rgb = ImageEnhance.Brightness(Image.merge("RGB", (r, g, b))).enhance(dim_factor)
        src = Image.merge("RGBA", (*rgb.split(), a))

    warped = _apply_scroll_wave_and_jaw(
        src,
        rig,
        jaw_drop_px=jaw_drop_px,
        scroll_amp_px=scroll_amp_px,
        scroll_phase=scroll_phase,
        scroll_freq=scroll_freq,
    )
    pad_x = (warped.width - src.width) / 2.0

    tw = max(1, int(round(warped.width * base_scale * scale_x)))
    th = max(1, int(round(warped.height * base_scale * scale_y)))
    scaled = warped.resize((tw, th), Image.Resampling.LANCZOS)
    rotated = scaled.rotate(angle_deg, resample=Image.Resampling.BICUBIC, expand=True)

    px = int(round((CELL_W - rotated.width) / 2.0 + dx))
    py = int(round(CELL_H * anchor_y_ratio - rotated.height + dy))

    cell = Image.new("RGBA", (CELL_W, CELL_H), (0, 0, 0, 0))
    cell.alpha_composite(rotated, (px, py))

    cx_w = warped.width / 2.0
    cy_w = warped.height / 2.0
    rad = math.radians(-angle_deg)
    cos_a = math.cos(rad)
    sin_a = math.sin(rad)

    def xform(pt: tuple[float, float], extra_dy: float = 0.0) -> tuple[float, float]:
        lx = (pt[0] + pad_x - cx_w) * base_scale * scale_x
        ly = (pt[1] + extra_dy - cy_w) * base_scale * scale_y
        rx = lx * cos_a - ly * sin_a
        ry = lx * sin_a + ly * cos_a
        return px + rotated.width / 2.0 + rx, py + rotated.height / 2.0 + ry

    pts = {
        "optic": xform(rig["optic"]),
        "dish": xform(rig["dish"]),
        "thruster": xform(rig["thruster"], extra_dy=jaw_drop_px * 0.55),
        "skull": xform(rig["skull_center"]),
        "candle_0": xform(rig["candles"][0]),
        "candle_1": xform(rig["candles"][min(1, len(rig["candles"]) - 1)]),
        "candle_2": xform(rig["candles"][min(2, len(rig["candles"]) - 1)]),
    }
    return cell, pts


def _fx_candle_glow(cell: Image.Image, pts: dict[str, tuple[float, float]], phase: float) -> Image.Image:
    overlay = Image.new("RGBA", cell.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    for idx, key in enumerate(("candle_0", "candle_1", "candle_2")):
        cx, cy = pts[key]
        flicker = 0.78 + 0.22 * math.sin(phase * 2.0 + idx * 1.9)
        r = 7.5 * flicker
        d.ellipse([cx - r, cy - r * 1.8, cx + r, cy - r * 0.1], fill=(255, 175, 58, int(92 * flicker)))
        d.ellipse([cx - r * 0.45, cy - r * 1.35, cx + r * 0.45, cy - r * 0.35], fill=(255, 244, 175, int(145 * flicker)))
    glow = overlay.filter(ImageFilter.GaussianBlur(2.0))
    return Image.alpha_composite(cell, glow)


def _fx_thruster_plume(
    cell: Image.Image,
    origin: tuple[float, float],
    *,
    length: float,
    root_width: float,
    phase: float,
    tilt_dx: float = 0.0,
    tight_taper: bool = False,
) -> Image.Image:
    """Grav-thruster exhaust plume (pinched plasma needle when tight_taper=True)."""
    overlay = Image.new("RGBA", cell.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    ox, oy = origin
    pulse = 0.88 + 0.16 * math.sin(phase * 3.0)
    plume_len = max(8.0, length * pulse)
    rw = root_width * (0.72 if tight_taper else 1.0)
    tip_x = ox + tilt_dx
    tip_y = min(CELL_H - 6.0, oy + plume_len)

    if tight_taper:
        mid_y = oy + (tip_y - oy) * 0.36
        outer_pts = [
            (ox - rw, oy),
            (ox + rw, oy),
            (ox + rw * 0.44 + tilt_dx * 0.35, mid_y),
            (tip_x + 1.1, tip_y),
            (tip_x - 1.1, tip_y),
            (ox - rw * 0.44 + tilt_dx * 0.35, mid_y),
        ]
        core_pts = [
            (ox - rw * 0.45, oy + 1),
            (ox + rw * 0.45, oy + 1),
            (ox + tilt_dx * 0.72, oy + (tip_y - oy) * 0.72),
        ]
    else:
        outer_pts = [
            (ox - rw, oy),
            (ox + rw, oy),
            (tip_x + rw * 0.22, tip_y),
            (tip_x - rw * 0.22, tip_y),
        ]
        core_pts = [
            (ox - rw * 0.50, oy + 1),
            (ox + rw * 0.50, oy + 1),
            (ox + tilt_dx * 0.65, oy + (tip_y - oy) * 0.65),
        ]

    d.polygon(outer_pts, fill=(48, 206, 255, 195))
    d.polygon(core_pts, fill=(224, 250, 255, 238))
    halo = overlay.filter(ImageFilter.GaussianBlur(1.8))
    out = Image.alpha_composite(cell, halo)
    return Image.alpha_composite(out, overlay)


def _fx_vox_arcs(cell: Image.Image, origin: tuple[float, float], phase: float) -> Image.Image:
    """Concentric brass/amber vox-chime greeting arcs from the servo-skull dish."""
    overlay = Image.new("RGBA", cell.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    ox, oy = origin
    for i in range(3):
        t = ((phase / (2.0 * math.pi)) + i / 3.0) % 1.0
        radius = 8.0 + t * 30.0
        alpha = int((1.0 - t) * 235)
        d.arc([ox - radius, oy - radius, ox + radius, oy + radius], start=300, end=60, fill=(255, 208, 92, alpha), width=3)
    return Image.alpha_composite(cell, overlay)


def _fx_sonar_beacon(cell: Image.Image, origin: tuple[float, float], phase: float) -> Image.Image:
    """Rhythmic amber optic sonar/beacon ring for waiting state."""
    overlay = Image.new("RGBA", cell.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    ox, oy = origin
    for i in range(2):
        t = ((phase / (2.0 * math.pi)) + i * 0.5) % 1.0
        r = 6.0 + t * 30.0
        alpha = int((1.0 - t * 0.85) * 240)
        d.ellipse([ox - r, oy - r, ox + r, oy + r], outline=(255, 206, 86, alpha), width=2)
    core_a = int(120 + 95 * math.sin(phase * 2.0))
    d.ellipse([ox - 4.5, oy - 4.5, ox + 4.5, oy + 4.5], fill=(255, 232, 148, core_a))
    return Image.alpha_composite(cell, overlay)


def _fx_cogitator_sparks(cell: Image.Image, pts: dict[str, tuple[float, float]], phase: float) -> Image.Image:
    """Bold 4-ray cogitator starburst sparks legible at scale 0.65."""
    overlay = Image.new("RGBA", cell.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    sx, sy = pts["skull"]

    anchors = [
        (sx - 44 + math.cos(phase) * 9, sy - 26 + math.sin(phase * 2.0) * 6, 1.0, (255, 224, 96)),
        (sx + 48 + math.sin(phase) * 8, sy - 32 + math.cos(phase * 1.5) * 7, 0.90, (124, 238, 255)),
        (sx + 38 + math.cos(phase + 2.1) * 10, sy + 10 + math.sin(phase + 1.0) * 6, 0.72, (255, 196, 82)),
    ]
    for idx, (ax, ay, strength, color) in enumerate(anchors):
        pulse = 0.72 + 0.48 * (0.5 + 0.5 * math.sin(phase * 2.0 + idx * 2.05))
        arm = 15.0 * strength * pulse
        diag = arm * 0.44
        half_w = max(2.2, 3.5 * strength * pulse)
        ax = _clamp(ax, 18.0, CELL_W - 18.0)
        ay = _clamp(ay, 18.0, CELL_H - 18.0)
        star = [
            (ax, ay - arm),
            (ax + half_w, ay - half_w),
            (ax + arm, ay),
            (ax + half_w, ay + half_w),
            (ax, ay + arm),
            (ax - half_w, ay + half_w),
            (ax - arm, ay),
            (ax - half_w, ay - half_w),
        ]
        d.polygon(star, fill=(*color, 240))
        d.line([(ax - diag, ay - diag), (ax + diag, ay + diag)], fill=(255, 252, 225, 210), width=2)
        d.line([(ax - diag, ay + diag), (ax + diag, ay - diag)], fill=(255, 252, 225, 210), width=2)
        d.ellipse([ax - 3.6, ay - 3.6, ax + 3.6, ay + 3.6], fill=(255, 255, 245, 255))

    glow = overlay.filter(ImageFilter.GaussianBlur(1.4))
    out = Image.alpha_composite(cell, glow)
    return Image.alpha_composite(out, overlay)


def _fx_failed_smoke_and_arcs(
    cell: Image.Image,
    pts: dict[str, tuple[float, float]],
    phase: float,
    frame_idx: int,
) -> Image.Image:
    """High-contrast curling grey smoke wisp + crisp blue-white short-circuit arcs."""
    smoke_layer = Image.new("RGBA", cell.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(smoke_layer)

    anchors = [pts["candle_0"], pts["candle_1"], pts["candle_2"]]
    for ci, (bx, by) in enumerate(anchors):
        for puff in range(4):
            t = ((phase / (2.0 * math.pi)) + puff * 0.25 + ci * 0.14) % 1.0
            curl = math.sin(t * math.pi * 2.4 + ci * 1.3) * (5.0 + t * 12.0)
            px = _clamp(bx + curl, 16.0, CELL_W - 16.0)
            py = _clamp(by - 2.0 - t * 24.0, 16.0, CELL_H - 16.0)
            rad = 4.0 + t * 8.0
            a_dark = int((1.0 - t * 0.72) * 215)
            a_mid = int((1.0 - t * 0.76) * 225)
            sd.ellipse([px - rad, py - rad * 0.85, px + rad, py + rad * 0.85], fill=(42, 46, 52, a_dark))
            sd.ellipse(
                [px - rad * 0.68, py - rad * 0.62 - 1.0, px + rad * 0.68, py + rad * 0.56],
                fill=(136, 142, 152, a_mid),
            )

    cx0, cy0 = pts["candle_1"]
    wisp_pts: list[tuple[float, float]] = []
    for step in range(14):
        s = step / 13.0
        wx = _clamp(cx0 + math.sin(s * math.pi * 2.5 - phase) * (5.0 + s * 14.0), 14.0, CELL_W - 14.0)
        wy = _clamp(cy0 - 1.0 - s * 27.0, 14.0, CELL_H - 14.0)
        wisp_pts.append((wx, wy))
    sd.line(wisp_pts, fill=(38, 42, 48, 200), width=9, joint="curve")
    sd.line(wisp_pts, fill=(168, 174, 184, 215), width=4, joint="curve")
    sd.line(wisp_pts[:10], fill=(214, 218, 226, 180), width=2, joint="curve")

    smoke_soft = smoke_layer.filter(ImageFilter.GaussianBlur(1.5))
    out = Image.alpha_composite(cell, smoke_soft)
    out = Image.alpha_composite(out, smoke_layer)

    arc_layer = Image.new("RGBA", cell.size, (0, 0, 0, 0))
    ad = ImageDraw.Draw(arc_layer)
    sx, sy = pts["skull"]
    dx, dy = pts["dish"]

    def draw_bolt(p0: tuple[float, float], p1: tuple[float, float], seed: int, alpha: int) -> None:
        segs = 5
        points: list[tuple[float, float]] = [p0]
        for k in range(1, segs):
            frac = k / segs
            jx = math.sin(seed * 7.3 + k * 4.1 + frame_idx * 2.7) * 9.0
            jy = math.cos(seed * 5.9 + k * 3.7 + frame_idx * 3.1) * 8.0
            points.append(
                (
                    _clamp(p0[0] + (p1[0] - p0[0]) * frac + jx, 8.0, CELL_W - 8.0),
                    _clamp(p0[1] + (p1[1] - p0[1]) * frac + jy, 8.0, CELL_H - 8.0),
                )
            )
        points.append(p1)
        ad.line(points, fill=(56, 198, 255, alpha), width=5)
        ad.line(points, fill=(235, 250, 255, min(255, alpha + 30)), width=2)

    if frame_idx % 2 == 0:
        draw_bolt((sx - 28, sy - 24), (sx + 26, sy + 4), 1, 220)
        draw_bolt((sx + 16, sy - 10), (dx + 8, dy + 8), 2, 210)
    else:
        draw_bolt((sx - 34, sy + 2), (sx + 14, sy - 26), 3, 215)
        draw_bolt((pts["optic"][0], pts["optic"][1]), (dx + 12, dy - 16), 4, 225)

    arc_glow = arc_layer.filter(ImageFilter.GaussianBlur(1.4))
    out = Image.alpha_composite(out, arc_glow)
    return Image.alpha_composite(out, arc_layer)


def _fx_auspex_beam(cell: Image.Image, origin: tuple[float, float], phase: float) -> Image.Image:
    """Wide, long sweeping crimson-amber auspex scan beam envelope."""
    overlay = Image.new("RGBA", cell.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    ox, oy = origin

    sweep_center_deg = math.sin(phase) * 24.0 + 10.0
    half_cone_deg = 24.0
    reach = min(CELL_W - ox - 8.0, 92.0)
    if reach < 44.0:
        reach = min(CELL_W - ox - 6.0, 62.0)
    reach = max(24.0, reach)

    ang1 = math.radians(sweep_center_deg - half_cone_deg)
    ang2 = math.radians(sweep_center_deg + half_cone_deg)
    steps = 10
    fan_pts: list[tuple[float, float]] = [(ox, oy)]
    for i in range(steps + 1):
        a = ang1 + (ang2 - ang1) * (i / steps)
        fx = _clamp(ox + math.cos(a) * reach, 6.0, CELL_W - 6.0)
        fy = _clamp(oy + math.sin(a) * reach, 8.0, CELL_H - 8.0)
        fan_pts.append((fx, fy))

    d.polygon(fan_pts, fill=(242, 68, 42, 68))
    inner_pts: list[tuple[float, float]] = [(ox, oy)]
    for i in range(steps + 1):
        a = math.radians(sweep_center_deg - half_cone_deg * 0.56 + (half_cone_deg * 1.12) * (i / steps))
        fx = _clamp(ox + math.cos(a) * (reach * 0.94), 6.0, CELL_W - 6.0)
        fy = _clamp(oy + math.sin(a) * (reach * 0.94), 8.0, CELL_H - 8.0)
        inner_pts.append((fx, fy))
    d.polygon(inner_pts, fill=(255, 164, 54, 92))

    d.line([(ox, oy), fan_pts[1]], fill=(255, 96, 56, 175), width=2)
    d.line([(ox, oy), fan_pts[-1]], fill=(255, 96, 56, 175), width=2)

    for ring in range(4):
        frac = ((phase / (2.0 * math.pi)) + ring * 0.25) % 1.0
        r = 10.0 + frac * (reach * 0.86)
        a_rib = int((1.0 - frac * 0.55) * 205)
        d.arc(
            [ox - r, oy - r, ox + r, oy + r],
            start=sweep_center_deg - half_cone_deg + 2.0,
            end=sweep_center_deg + half_cone_deg - 2.0,
            fill=(255, 212, 112, a_rib),
            width=2 if ring % 2 else 3,
        )

    d.ellipse([ox - 5.5, oy - 5.5, ox + 5.5, oy + 5.5], fill=(255, 102, 48, 225))
    d.ellipse([ox - 2.8, oy - 2.8, ox + 2.8, oy + 2.8], fill=(255, 240, 198, 250))

    beam_soft = overlay.filter(ImageFilter.GaussianBlur(1.6))
    out = Image.alpha_composite(cell, beam_soft)
    return Image.alpha_composite(out, overlay)


def _render_state_frames(
    base_sprite: Image.Image,
    rig: dict[str, Any],
    base_scale: float,
    state: str,
    frame_count: int = COLS,
) -> list[Image.Image]:
    """Render all 8 frames for one Codex row."""
    frames: list[Image.Image] = []
    for i in range(frame_count):
        phase = (2.0 * math.pi * i) / frame_count
        s = math.sin(phase)
        c = math.cos(phase)

        if state == "idle":
            cell, pts = _compose_cell(
                base_sprite,
                rig,
                base_scale=base_scale,
                dy=-6.0 + s * 6.0,
                angle_deg=s * 2.2,
                scroll_amp_px=5.5,
                scroll_phase=phase,
                scroll_freq=1.6,
            )
            cell = _fx_candle_glow(cell, pts, phase)

        elif state == "running-right":
            cell, pts = _compose_cell(
                base_sprite,
                rig,
                base_scale=base_scale,
                dx=c * 3.0 + 4.0,
                dy=-8.0 + abs(s) * -5.0,
                angle_deg=-10.5 + s * 2.5,
                scroll_amp_px=12.0,
                scroll_phase=phase * 2.0,
                scroll_freq=2.2,
            )
            cell = _fx_thruster_plume(
                cell,
                pts["thruster"],
                length=22.0,
                root_width=8.5,
                phase=phase,
                tilt_dx=-10.0,
                tight_taper=True,
            )
            cell = _fx_candle_glow(cell, pts, phase)

        elif state == "running-left":
            return []

        elif state == "waving":
            cell, pts = _compose_cell(
                base_sprite,
                rig,
                base_scale=base_scale,
                dx=-6.0 + s * 2.5,
                dy=-8.0 - abs(math.sin(phase * 2.0)) * 7.0,
                angle_deg=s * 7.5,
                jaw_drop_px=6.0 + max(0.0, math.sin(phase * 2.0)) * 8.0,
                scroll_amp_px=7.5,
                scroll_phase=phase,
            )
            cell = _fx_vox_arcs(cell, pts["dish"], phase)
            cell = _fx_candle_glow(cell, pts, phase)

        elif state == "jumping":
            dy_curve = [4.0, 10.0, 0.0, -8.0, -12.0, -6.0, 2.0, 8.0][i % 8]
            sx_curve = [1.0, 1.06, 0.96, 0.94, 0.96, 0.98, 1.03, 1.05][i % 8]
            sy_curve = [1.0, 0.93, 1.02, 1.04, 1.02, 1.00, 0.97, 0.95][i % 8]
            jaw_curve = [0.0, 0.0, 6.0, 14.0, 18.0, 12.0, 4.0, 0.0][i % 8]
            plume_curve = [10.0, 16.0, 28.0, 32.0, 26.0, 20.0, 14.0, 10.0][i % 8]
            cell, pts = _compose_cell(
                base_sprite,
                rig,
                base_scale=base_scale * 0.90,
                dy=dy_curve - 4.0,
                angle_deg=math.sin(phase) * 4.0,
                scale_x=sx_curve,
                scale_y=sy_curve,
                jaw_drop_px=jaw_curve,
                scroll_amp_px=8.0,
                scroll_phase=phase,
                anchor_y_ratio=0.86,
            )
            cell = _fx_thruster_plume(
                cell,
                pts["thruster"],
                length=plume_curve,
                root_width=8.5,
                phase=phase,
                tilt_dx=s * 2.5,
                tight_taper=True,
            )
            cell = _fx_candle_glow(cell, pts, phase)

        elif state == "failed":
            cell, pts = _compose_cell(
                base_sprite,
                rig,
                base_scale=base_scale * 0.90,
                dx=math.sin(phase * 3.0) * 3.5,
                dy=3.0 + abs(s) * 2.5,
                angle_deg=6.0 + math.sin(phase * 2.0) * 5.0,
                jaw_drop_px=10.0 + abs(c) * 4.0,
                scroll_amp_px=4.0,
                scroll_phase=phase * 0.7,
                extinguish_candles=True,
                dim_factor=0.90,
                anchor_y_ratio=0.93,
            )
            cell = _fx_failed_smoke_and_arcs(cell, pts, phase, i)

        elif state == "waiting":
            cell, pts = _compose_cell(
                base_sprite,
                rig,
                base_scale=base_scale,
                dy=-5.0 + s * 4.5,
                angle_deg=-3.5 + s * 3.5,
                scroll_amp_px=5.0,
                scroll_phase=phase,
            )
            cell = _fx_sonar_beacon(cell, pts["optic"], phase)
            cell = _fx_candle_glow(cell, pts, phase)

        elif state == "running":
            cell, pts = _compose_cell(
                base_sprite,
                rig,
                base_scale=base_scale,
                dx=c * 1.5,
                dy=-4.0 + math.sin(phase * 2.0) * 4.5,
                angle_deg=-7.0 + math.sin(phase * 2.0) * 2.5,
                jaw_drop_px=abs(math.sin(phase * 4.0)) * 11.0,
                scroll_amp_px=8.0,
                scroll_phase=phase * 2.0,
            )
            cell = _fx_cogitator_sparks(cell, pts, phase)
            cell = _fx_candle_glow(cell, pts, phase)

        elif state == "review":
            cell, pts = _compose_cell(
                base_sprite,
                rig,
                base_scale=base_scale * 0.90,
                dx=-26.0,
                dy=-4.0 + s * 3.5,
                angle_deg=-4.5 + s * 1.8,
                scroll_amp_px=6.5,
                scroll_phase=phase,
            )
            cell = _fx_auspex_beam(cell, pts["optic"], phase)
            cell = _fx_candle_glow(cell, pts, phase)

        else:
            raise ValueError(f"Unknown Codex state: {state}")

        frames.append(_clear_transparent_rgb(cell))
    return frames


def _is_multi_pose_outlier(max_w: int, max_h: int, med_w: int, med_h: int) -> bool:
    return max_w > max(med_w * 2.2, med_w + 64) or max_h > max(med_h * 2.2, med_h + 64)


def _validate_atlas_local(atlas: Image.Image) -> dict[str, Any]:
    """Mirror agent/pet/generate/atlas.py validate_atlas checks locally + per-row metrics."""
    errors: list[str] = []
    warnings: list[str] = []
    filled_states: list[str] = []
    row_metrics: dict[str, Any] = {}

    if atlas.size != (ATLAS_W, ATLAS_H):
        errors.append(f"expected {ATLAS_W}x{ATLAS_H}, got {atlas.width}x{atlas.height}")
        return {"ok": False, "errors": errors, "warnings": warnings, "filled_states": [], "rows": {}}

    all_boxes: list[tuple[int, int, int, int]] = []
    boxes_by_state: dict[str, list[tuple[int, int, int, int]]] = {}

    for row_idx, state in enumerate(CODEX_STATE_ROWS):
        boxes: list[tuple[int, int, int, int]] = []
        edge_touches = 0
        for col in range(COLS):
            cell = atlas.crop((col * CELL_W, row_idx * CELL_H, (col + 1) * CELL_W, (row_idx + 1) * CELL_H))
            bbox = cell.getbbox()
            if bbox is not None:
                boxes.append(bbox)
                if bbox[0] <= 0 or bbox[1] <= 0 or bbox[2] >= CELL_W or bbox[3] >= CELL_H:
                    edge_touches += 1
        boxes_by_state[state] = boxes
        all_boxes.extend(boxes)
        if boxes:
            filled_states.append(state)
            ws = sorted(b[2] - b[0] for b in boxes)
            hs = sorted(b[3] - b[1] for b in boxes)
            med_w = ws[len(ws) // 2]
            med_h = hs[len(hs) // 2]
            row_metrics[state] = {
                "row": row_idx,
                "frames": len(boxes),
                "hermes_check_count": HERMES_ROW_CHECK_COUNTS[state],
                "median_w": med_w,
                "median_h": med_h,
                "max_w": max(ws),
                "max_h": max(hs),
                "edge_touches": edge_touches,
            }
            if len(boxes) < COLS:
                warnings.append(f"state '{state}' has {len(boxes)}/{COLS} populated frames")
            if edge_touches:
                warnings.append(f"state '{state}' touches cell edge in {edge_touches}/{len(boxes)} frames")
        else:
            errors.append(f"state '{state}' has no frames")

    if all_boxes:
        g_ws = sorted(b[2] - b[0] for b in all_boxes)
        g_hs = sorted(b[3] - b[1] for b in all_boxes)
        global_med_w = g_ws[len(g_ws) // 2]
        global_med_h = g_hs[len(g_hs) // 2]
        if global_med_h < max(56, round(CELL_H * 0.28)):
            errors.append(f"sprites too small (median height {global_med_h}px)")
        for state, boxes in boxes_by_state.items():
            if len(boxes) <= 1:
                continue
            m = row_metrics[state]
            if _is_multi_pose_outlier(m["max_w"], m["max_h"], m["median_w"], m["median_h"]):
                errors.append(f"state '{state}' contains a multi-pose outlier")
            if m["median_w"] < max(32, round(global_med_w * 0.42)) or m["median_h"] < max(40, round(global_med_h * 0.50)):
                errors.append(f"state '{state}' appears collapsed ({m['median_w']}x{m['median_h']}px vs global {global_med_w}x{global_med_h}px)")
    else:
        errors.append("atlas is empty")

    residue = _count_transparent_rgb_residue(atlas)
    if residue:
        errors.append(f"{residue} transparent pixels retain RGB residue")

    return {
        "ok": not errors,
        "width": atlas.width,
        "height": atlas.height,
        "transparent_rgb_residue": residue,
        "errors": errors,
        "warnings": warnings,
        "filled_states": filled_states,
        "total_populated_cells": len(all_boxes),
        "rows": row_metrics,
    }


def _build_qa_sheet(atlas: Image.Image) -> Image.Image:
    """Create a labelled 9x8 checkerboard QA sheet inspecting all 72 cells."""
    label_w = 138
    header_h = 34
    cw, ch = 128, 138
    sheet = Image.new("RGBA", (label_w + COLS * cw, header_h + ROWS * ch), (24, 24, 28, 255))
    d = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()

    for c in range(COLS):
        d.text((label_w + c * cw + cw // 2 - 12, 10), f"f{c}", fill=(180, 184, 194, 255), font=font)

    for r, state in enumerate(CODEX_STATE_ROWS):
        ry = header_h + r * ch
        d.text((10, ry + ch // 2 - 8), f"{r}: {state}", fill=(228, 214, 178, 255), font=font)
        for c in range(COLS):
            cx = label_w + c * cw
            tile = 16
            for ty in range(0, ch, tile):
                for tx in range(0, cw, tile):
                    tone = (42, 44, 50, 255) if ((tx // tile) + (ty // tile)) % 2 == 0 else (30, 32, 37, 255)
                    d.rectangle([cx + tx, ry + ty, min(cx + cw, cx + tx + tile), min(ry + ch, ry + ty + tile)], fill=tone)
            cell = atlas.crop((c * CELL_W, r * CELL_H, (c + 1) * CELL_W, (r + 1) * CELL_H))
            thumb = cell.resize((cw, ch), Image.Resampling.LANCZOS)
            sheet.alpha_composite(thumb, (cx, ry))
            d.rectangle([cx, ry, cx + cw - 1, ry + ch - 1], outline=(72, 76, 86, 180), width=1)
    return sheet.convert("RGB")


def _build_key_poses_sheet(atlas: Image.Image) -> Image.Image:
    """Create a 2x4 zoom showcase of key poses."""
    picks = [
        ("idle", 0, 2),
        ("running-right", 1, 2),
        ("waving", 3, 2),
        ("jumping (tight plume)", 4, 4),
        ("failed (smoke + arcs)", 5, 2),
        ("waiting (beacon)", 6, 3),
        ("running (bold sparks)", 7, 2),
        ("review (wide auspex)", 8, 2),
    ]
    cols_p, rows_p = 4, 2
    pw, ph = 240, 276
    pad = 14
    title_h = 34
    canvas = Image.new(
        "RGBA",
        (cols_p * pw + (cols_p + 1) * pad, rows_p * (ph + title_h) + (rows_p + 1) * pad),
        (20, 21, 26, 255),
    )
    d = ImageDraw.Draw(canvas)
    font = ImageFont.load_default()

    for idx, (label, row, col) in enumerate(picks):
        gx = idx % cols_p
        gy = idx // cols_p
        x0 = pad + gx * (pw + pad)
        y0 = pad + gy * (ph + title_h + pad)
        tile = 20
        for ty in range(0, ph - 16, tile):
            for tx in range(0, pw, tile):
                tone = (44, 46, 54, 255) if ((tx // tile) + (ty // tile)) % 2 == 0 else (30, 32, 38, 255)
                d.rectangle(
                    [x0 + tx, y0 + title_h + ty, min(x0 + pw, x0 + tx + tile), min(y0 + title_h + ph - 16, y0 + title_h + ty + tile)],
                    fill=tone,
                )
        cell = atlas.crop((col * CELL_W, row * CELL_H, (col + 1) * CELL_W, (row + 1) * CELL_H))
        zoom = cell.resize((pw, int(round(CELL_H * (pw / CELL_W)))), Image.Resampling.LANCZOS)
        canvas.alpha_composite(zoom, (x0, y0 + title_h))
        d.rectangle([x0, y0 + title_h, x0 + pw - 1, y0 + title_h + ph - 16], outline=(112, 96, 68, 220), width=2)
        d.text((x0 + 6, y0 + 10), label, fill=(240, 220, 172, 255), font=font)

    return canvas.convert("RGB")


def _write_outputs(
    atlas: Image.Image,
    out_dir: Path,
    report: dict[str, Any],
    *,
    meta: dict[str, Any],
    write_previews: bool = True,
) -> dict[str, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    webp_path = out_dir / "spritesheet.webp"
    pet_json_path = out_dir / "pet.json"
    atlas_png = out_dir / "nine_atlas.png"
    preview_dir = out_dir / "preview"
    qa_sheet_path = preview_dir / "nine_qa_sheet.png"
    key_poses_path = preview_dir / "nine_key_poses.png"
    report_path = out_dir / "validation_report.json"

    atlas.save(webp_path, format="WEBP", lossless=True, quality=100, method=6, exact=True)

    pet_meta = {
        "id": PET_SLUG,
        "displayName": PET_DISPLAY_NAME,
        "description": PET_DESCRIPTION,
        "spritesheetPath": "spritesheet.webp",
        "createdBy": "generator",
    }
    pet_json_path.write_text(json.dumps(pet_meta, indent=2) + "\n", encoding="utf-8")

    outputs: dict[str, Path] = {
        "spritesheet_webp": webp_path,
        "pet_json": pet_json_path,
        "report": report_path,
    }
    if write_previews:
        preview_dir.mkdir(parents=True, exist_ok=True)
        atlas.save(atlas_png, format="PNG")
        _build_qa_sheet(atlas).save(qa_sheet_path, format="PNG")
        _build_key_poses_sheet(atlas).save(key_poses_path, format="PNG")
        outputs["atlas_png"] = atlas_png
        outputs["qa_sheet"] = qa_sheet_path
        outputs["key_poses"] = key_poses_path

    full_report = {
        **report,
        "meta": meta,
        "webp_bytes": webp_path.stat().st_size,
    }
    report_path.write_text(json.dumps(full_report, indent=2) + "\n", encoding="utf-8")
    return outputs


def _try_hermes_validate(sheet_path: Path, hermes_root: Path | None) -> dict[str, Any] | None:
    if not hermes_root or not hermes_root.is_dir():
        return None
    if str(hermes_root) not in sys.path:
        sys.path.insert(0, str(hermes_root))
    try:
        from agent.pet.generate.atlas import validate_atlas  # type: ignore[import-not-found]
        return validate_atlas(sheet_path)
    except Exception as exc:
        return {"ok": False, "error": f"Could not run Hermes validate_atlas: {exc}"}


def _install_to_hermes(outputs: dict[str, Path], *, hermes_home: Path, hermes_root: Path | None, use_register: bool) -> None:
    if use_register and hermes_root and hermes_root.is_dir():
        if str(hermes_root) not in sys.path:
            sys.path.insert(0, str(hermes_root))
        from agent.pet.store import register_local_pet  # type: ignore[import-not-found]

        register_local_pet(
            outputs["spritesheet_webp"],
            slug=PET_SLUG,
            display_name=PET_DISPLAY_NAME,
            description=PET_DESCRIPTION,
        )
        print(f"[ok] Registered pet '{PET_SLUG}' via agent.pet.store.register_local_pet")
        return

    dest = hermes_home / "pets" / PET_SLUG
    dest.mkdir(parents=True, exist_ok=True)
    shutil.copy2(outputs["spritesheet_webp"], dest / "spritesheet.webp")
    shutil.copy2(outputs["pet_json"], dest / "pet.json")
    print(f"[ok] Installed spritesheet.webp + pet.json -> {dest}")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build Nine (Os Capitis IX) Hermes pet spritesheet v2.")
    parser.add_argument(
        "--plate",
        type=Path,
        default=SCRIPT_DIR / "skull-ix-bust.webp",
        help="Path to source servo-skull PNG/WebP cut-out (default: bundled skull-ix-bust.webp).",
    )
    parser.add_argument(
        "--rig",
        type=Path,
        default=SCRIPT_DIR / "rig_bust.json",
        help="Optional rig JSON with landmark coordinates (default: bundled rig_bust.json).",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=SCRIPT_DIR,
        help="Output directory for spritesheet.webp, pet.json, preview sheets, and report.",
    )
    parser.add_argument(
        "--hermes-root",
        type=Path,
        default=None,
        help="Optional Hermes repo root for upstream validate_atlas / register_local_pet.",
    )
    parser.add_argument(
        "--hermes-home",
        type=Path,
        default=Path.home() / ".hermes",
        help="Hermes home directory used by --install (default: ~/.hermes).",
    )
    parser.add_argument("--skull-boost", type=float, default=1.15, help="Vertical compaction factor for tall scroll plates.")
    parser.add_argument("--scale-hint", type=float, default=0.90, help="Recommended display.pet.scale value.")
    parser.add_argument("--no-previews", action="store_true", help="Skip writing nine_atlas.png and preview PNGs.")
    parser.add_argument("--self-test", action="store_true", help="Synthesize a servo-skull plate and run full build + QA.")
    parser.add_argument("--install", action="store_true", help="Copy spritesheet.webp and pet.json into <hermes-home>/pets/nine/.")
    parser.add_argument("--register", action="store_true", help="With --install and --hermes-root, call register_local_pet().")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    if args.self_test:
        raw_plate, raw_rig = _build_synthetic_plate()
        source_label = "synthetic://self-test-servo-skull"
    else:
        if not args.plate.is_file():
            print(f"[error] Source plate not found: {args.plate}", file=sys.stderr)
            print("        Pass --plate PATH or run with --self-test.", file=sys.stderr)
            return 2
        with Image.open(args.plate) as opened:
            raw_plate = opened.convert("RGBA")
        raw_rig = _load_rig(args.rig)
        source_label = args.plate.name

    base_sprite, rig = _compact_plate(raw_plate, raw_rig, skull_boost=args.skull_boost)
    base_scale = min(148.0 / max(1.0, rig["height"]), 118.0 / max(1.0, rig["width"]))

    frames_by_state: dict[str, list[Image.Image]] = {}
    for state in CODEX_STATE_ROWS:
        if state == "running-left":
            continue
        frames_by_state[state] = _render_state_frames(base_sprite, rig, base_scale, state, COLS)

    # Per-frame horizontal mirror (matches agent/pet/generate/atlas.py mirror_frames)
    frames_by_state["running-left"] = [
        f.transpose(Image.Transpose.FLIP_LEFT_RIGHT) for f in frames_by_state["running-right"]
    ]

    atlas = Image.new("RGBA", (ATLAS_W, ATLAS_H), (0, 0, 0, 0))
    for row_idx, state in enumerate(CODEX_STATE_ROWS):
        for col_idx, frame in enumerate(frames_by_state[state][:COLS]):
            atlas.alpha_composite(frame, (col_idx * CELL_W, row_idx * CELL_H))
    atlas = _clear_transparent_rgb(atlas)

    report = _validate_atlas_local(atlas)
    meta = {
        "source": source_label,
        "self_test": bool(args.self_test),
        "skull_boost": args.skull_boost,
        "base_scale": round(base_scale, 4),
        "compacted_size": rig["compacted_size"],
        "scale_hint": args.scale_hint,
        "note_hermes_frames_per_state": (
            "All 8 columns are packed cleanly per row (1536x1872). "
            "Upstream agent/pet/render.py currently caps non-roam rows at FRAMES_PER_STATE=6 "
            "while running-right, running-left, and failed render all 8."
        ),
    }

    outputs = _write_outputs(atlas, args.out_dir, report, meta=meta, write_previews=not args.no_previews)

    upstream_check = _try_hermes_validate(outputs["spritesheet_webp"], args.hermes_root)
    if upstream_check is not None:
        report["hermes_validate_atlas"] = upstream_check
        outputs["report"].write_text(
            json.dumps({**report, "meta": meta, "webp_bytes": outputs["spritesheet_webp"].stat().st_size}, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"[check] Hermes validate_atlas ok={upstream_check.get('ok')} errors={upstream_check.get('errors')}")

    print(
        f"[ok] Built Nine v2 atlas ({ATLAS_W}x{ATLAS_H}, {report['total_populated_cells']}/{ROWS * COLS} cells) "
        f"-> {outputs['spritesheet_webp']} ({outputs['spritesheet_webp'].stat().st_size:,} bytes)"
    )
    print(f"[qa] ok={report['ok']} residue={report['transparent_rgb_residue']} errors={len(report['errors'])} warnings={len(report['warnings'])}")
    if report["warnings"]:
        for w in report["warnings"]:
            print(f"     warn: {w}")
    if report["errors"]:
        for e in report["errors"]:
            print(f"     ERROR: {e}", file=sys.stderr)
        return 1

    if args.install:
        _install_to_hermes(outputs, hermes_home=args.hermes_home, hermes_root=args.hermes_root, use_register=args.register)

    print(f"[tip] Recommended display.pet.scale: {args.scale_hint} (run: hermes pets scale {args.scale_hint})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
