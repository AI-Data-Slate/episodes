# Nine (Os Capitis IX) — Hermes Pet & Desktop Companion

Shareable [Hermes Agent](https://github.com/NousResearch/hermes-agent) companion pet package for **Nine (`Os Capitis IX`)**, the cyber-skull mascot of [AI Data Slate](https://www.youtube.com/@AIDataSlate).

Built from the public `skull-ix-bust.webp` cut-out (`348×420` RGBA, from [`AI-Data-Slate/ai-data-slate.github.io`](https://github.com/AI-Data-Slate/ai-data-slate.github.io/blob/main/static/art/skull-ix-bust.webp)) into the canonical `1536×1872` (8×9) Codex lossless RGBA WebP atlas.

![Nine key poses preview](preview/nine_key_poses.png)

## What's included

| Path | Purpose |
|---|---|
| `spritesheet.webp` | Ready-to-use `1536×1872` lossless RGBA WebP atlas (9 states × 8 frames, zero transparent RGB residue). |
| `pet.json` | Canonical Hermes / Petdex metadata (`id: "nine"`). |
| `nine-companion/plugin.js` | Optional `@hermes/plugin-sdk` desktop/web plugin adding in-character speech bubbles, toggleable Web Audio vox/SFX chimes, a status-bar toggle (`IX`), command-palette actions, and a settings page. |
| `build_nine_pet_v2.py` | Pure Pillow + stdlib builder (no `numpy` or `cv2` required) to rebuild from `skull-ix-bust.webp`, your own plate/rig, or `--self-test`. |
| `skull-ix-bust.webp` & `rig_bust.json` | Public source cut-out and approximate landmark coordinates used to build `spritesheet.webp`. |
| `install_nine_pet.sh` | Safe installer with backup/rollback, `--dry-run`, `--rebuild`, `--select`, and `--scale`. |
| `preview/nine_key_poses.png` & `preview/nine_qa_sheet.png` | Key-pose showcase and full 9×8 frame QA grid. |

## Quick install

```bash
cd pets/nine
./install_nine_pet.sh --select --scale 0.90
```

Or install manually without the script:

```bash
# Pet spritesheet
mkdir -p ~/.hermes/pets/nine
cp spritesheet.webp pet.json ~/.hermes/pets/nine/
hermes pets select nine
hermes pets scale 0.90

# Optional desktop/web companion plugin
mkdir -p ~/.hermes/desktop-plugins/nine-companion
cp nine-companion/plugin.js ~/.hermes/desktop-plugins/nine-companion/plugin.js
```

In Hermes Desktop, run `Cmd/Ctrl+K` → **Reload desktop plugins** if the plugin does not hot-reload automatically.

## Nine Companion plugin features

- **Speech bubbles** reacting to `host.state.busy`, `host.state.awaitingResponse`, and gateway events (`tool`, `reasoning`/`thinking`, `clarify`/`approval`, `error`/`failed`, `complete`) with non-repeating Os Capitis IX lines and cooldowns.
  - Feature-detects `ctx.pet?.say` (falls back cleanly to status-bar indicator / optional toast mode on older desktop builds without `ctx.pet`).
- **Optional Web Audio vox/SFX chimes** (off by default, unlocked lazily on first click or keypress, zero external audio assets).
- **Quick controls:** status-bar chip (`IX` click-to-mute), `Cmd/Ctrl+K` palette commands (`Nine: ...`), and **Settings → Plugins → Nine Companion** with volume, TTL, focus-quiet, and scale presets (`0.65×`–`1.2×`).

## Rebuild or customize

Requires Python 3 and Pillow (`PIL`):

```bash
# Rebuild from the bundled public bust cut-out
python3 build_nine_pet_v2.py

# Build from a custom plate & rig JSON
python3 build_nine_pet_v2.py --plate path/to/plate.png --rig path/to/rig.json --out-dir ./out

# Verify pipeline with a synthetic cyber-skull placeholder
python3 build_nine_pet_v2.py --self-test --out-dir /tmp/nine_selftest
```

### Animation rows (`1536×1872`, `192×208` cells)

| Row | State | Frames | Polish |
|---:|---|---:|---|
| 0 | `idle` | 8 | Gentle hover, parchment sway, warm candle glow |
| 1 | `running-right` | 8 | Forward lean, tapered grav-thruster jet |
| 2 | `running-left` | 8 | Per-frame horizontal mirror of `running-right` |
| 3 | `waving` | 8 | Concentric amber vox-chime arcs from brass dish |
| 4 | `jumping` | 8 | Crouch → apex cackle with tightly tapered downward thruster plume |
| 5 | `failed` | 8 | Extinguished crown candles, high-contrast curling grey smoke wisp, blue-white short-circuit arcs |
| 6 | `waiting` | 8 | Rhythmic amber optic sonar/beacon ring |
| 7 | `running` | 8 | Hunched cogitation, jaw chatter, bold 4-ray starburst sparks (legible at `0.65×`) |
| 8 | `review` | 8 | Wide, sweeping crimson-amber auspex scan beam fan with ribbed scan arcs |

*Note:* All 8 columns are packed cleanly per row for Petdex and custom viewers. Upstream Hermes `agent/pet/render.py` currently caps non-roam rows at `FRAMES_PER_STATE = 6` (`running-right`, `running-left`, and `failed` render all 8). Also, because only a right-facing bust view is public, `running-left` uses per-frame horizontal mirroring (which flips the cybernetic optic side in that roam row).

## Uninstall / rollback

```bash
# Restore a previous ~/.hermes/pets/nine backup created by install_nine_pet.sh
./install_nine_pet.sh --rollback ~/.hermes/backups/nine-pet-<timestamp>

# Remove the optional desktop plugin
rm -rf ~/.hermes/desktop-plugins/nine-companion
```
