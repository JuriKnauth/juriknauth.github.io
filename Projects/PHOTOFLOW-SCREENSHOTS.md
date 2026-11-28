# PhotoFlow website screenshot plan

Pair every published asset as **`prePhotoFlow{Name}.webp`** + **`prePhotoFlow{Name}.jpg`** (and full-size `PhotoFlow{Name}.*` on the detail page if needed). Regenerate WebP after new captures:

```powershell
python D:\Webpage\juriknauth.github.io\scripts\convert-photoflow-assets.py
```

## Priority captures (detail page subsections)

| # | Subsection anchor | What to show | Why |
|---|-------------------|--------------|-----|
| 1 | `#Theater` | **Shipped** — fullscreen slideshow + location/date overlay | Core product — couch slideshow |
| 2 | `#MainMenu` | F10 main menu open over a photo | Shows navigation without mouse-heavy UI |
| 3 | `#Search` | **Shipped** — Search panel: NL + filters + AI grid | Differentiator (offline + optional AI) |
| 4 | `#Motion` | Live pair or video with transport bar / paused frame | Motion-pictures story |
| 5 | `#Options` or `#Help` | Options (language DE) or Help “Start here” | Polish + localization (pick one) |

**Optional later:** playlists picker, quiz overlay, search index progress — only if the page feels thin.

## Hub card (`Projects.html`)

Use **`Images/prePhotoFlowCover.webp`** + **`.jpg`** — full **app icon** (`PhotoFlowAppIcon.png`): trim outer black only, scale to fit **640×360** 16:9.

## Detail page hero

**`Images/PhotoFlowCover.*`** — same treatment at **1280×720**. Regenerate with `scripts/resize-photoflow-hd.py`.

## Carousel (`Projects/PhotoFlow/Carousel/`)

Two slides (Theater, Search). Lightbox uses **`PhotoFlowTheater`** / **`PhotoFlowSearch`** at **1920×1080**; thumbnails on the page use **`prePhotoFlow*`** at **1280×720**. Wire like `AShotInTheDark` (`<a class="article" href="…/Carousel/N.html">`).

## Capture tips

- **Resolution:** 1920×1080 or native display; export JPG ~85% quality, then run converter for WebP.
- **Privacy:** Use your own library or redacted paths; blur faces/plates if the page is public.
- **Motion still:** Pause on a strong frame; avoid black first frame.
- **Search:** Use a query that returns a few rows (not an empty grid).

## HTML wiring

When files exist, add a `Screenshots` block on `PhotoFlow.html` (mirror `SwearToGod` carousel columns): one `nested-column` per image with `<picture><source webp><img jpg>`.