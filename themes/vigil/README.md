# The Vigil: Hermes Theme

A candle-lit cogitator theme for [Hermes Agent](https://github.com/NousResearch/hermes-agent): phosphor green on black glass, brass rules and bone text, with flickering candles, swinging censers and drifting incense beside your chats.

![The Vigil theme preview](preview/vigil.webp)

*Preview rendered on a test page with the theme's own stylesheet and plugin. It is not a screenshot of the Hermes app.*

## What's included

| Path | Purpose |
|---|---|
| `vigil.yaml` | The skin. Its colours apply to the CLI, TUI and desktop; its extra styling applies to the desktop and web apps. |
| `vigil-theme/plugin.js` | Desktop plugin with the fonts, cathedral backdrop and animation. Everything is inlined, so nothing loads from the network. |
| `install_vigil_theme.sh` | Installer. Backs up any file it would change. |
| `licenses/` | SIL Open Font Licence texts for the bundled fonts. |

## Quick install

```bash
git clone https://github.com/AI-Data-Slate/episodes.git
cd episodes/themes/vigil
./install_vigil_theme.sh --select
```

Add `--dry-run` to see what it would do first. To install by hand:

```bash
mkdir -p ~/.hermes/skins ~/.hermes/desktop-plugins/vigil-theme
cp vigil.yaml ~/.hermes/skins/
cp vigil-theme/plugin.js ~/.hermes/desktop-plugins/vigil-theme/
hermes config set display.skin vigil
```

If the candles or backdrop do not appear, press `Cmd/Ctrl+K` and run **Reload desktop plugins**, or refresh the web app.

## Good to know

- Candles and censers stay in the empty margins beside the conversation. They shrink, then disappear, in narrow chats.
- The animation pauses when the window is hidden and stays still if your system asks for reduced motion.
- To turn it off or on, press `Cmd/Ctrl+K` and run **Vigil: toggle candles and incense**.
- The plugin does nothing visible unless the `vigil` skin is active.

## Uninstall

```bash
hermes config set display.skin default
rm ~/.hermes/skins/vigil.yaml
rm -r ~/.hermes/desktop-plugins/vigil-theme
```

## Credits

The fonts are Cinzel, Share Tech Mono and Spectral, under the SIL Open Font Licence 1.1. The painted backdrop, candles and censer were made for AI Data Slate with Google's Gemini image model.
