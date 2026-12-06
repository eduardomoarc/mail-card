# mail-card

HTML email signatures for Gmail and Outlook, with icons and clickable links.

**Page:** https://eduardomoarc.github.io/mail-card/

## Usage

1. Open the page and pick an option (A–G).
2. Click **Copiar firma** (copy signature).
3. Paste (Ctrl+V) into:
   - **Gmail:** ⚙️ → See all settings → General → Signature → Create new.
   - **Outlook web:** ⚙️ → Mail → Compose and reply → Email signature.
   - **Outlook desktop:** File → Options → Mail → Signatures.
4. Send yourself a test email to check icons and links.

## Options

| Option | Style | Suggested use |
|---|---|---|
| A | Classic, centered | Business card |
| B | Horizontal with gradient bar | Full signature |
| C | Dark | Eye-catching signature |
| D | Compact, text-only stack | Replies in threads |
| E | Compact horizontal | Full signature, shorter |
| F | Like E, location on the right | Full signature, shortest |
| G | Like F, with larger text | Main signature |

## Structure

```
build.py        # generates index.html (python3 build.py)
index.html      # the 7 signatures + copy buttons
signature.html  # text-only signature, no images
icons/          # 2x PNGs used by the signatures
```

Each signature is a table with inline styles (the only thing Gmail and Outlook reliably honor).
On copy, `icons/` paths are rewritten to absolute GitHub Pages URLs
(`BASE` constant in `build.py`), since email clients need publicly hosted images.

Edit `build.py` and run `python3 build.py` instead of editing `index.html` by hand.
Labels use non-breaking spaces because Gmail mobile ignores `white-space:nowrap`.
Horizontal options (B, E, F, G) stay side by side on phones (Gmail scales them down);
A, C and D use `<table align="left">` blocks that stack on narrow screens.

## Notes

- Icons are served from GitHub Pages (Settings → Pages → `main` / root). If you rename the
  repo or the user, update `BASE` in `build.py`, rebuild and copy the signature again.
- Outlook blocks images until the recipient allows them; until then the `alt` text is shown.
- Outlook desktop renders gradients as solid blue.
- To change an icon, replace the PNG keeping the same name; signatures already in use pick it up automatically.

## Credits

- Brand icons: [Simple Icons](https://simpleicons.org/) (CC0). Logos are trademarks of their respective owners.
- Contact and AI icons: [Lucide](https://lucide.dev/) (ISC).
- Tux by Larry Ewing (lewing@isc.tamu.edu), created with The GIMP.

## License

Code under [MIT](LICENSE). Personal data and third-party logos are not covered by the license.
