# CRAFT public site

The source of [mchdeore.github.io/craft-wiki](https://mchdeore.github.io/craft-wiki/): the product page, the documentation and the videos. It is for people who use CRAFT. Developer documentation is kept with the code, not here.

## Where things are

| Path | What it is |
|---|---|
| `index.html` | The home page. Made by `tools/build_site.py` from `_data/features.json`; do not edit it by hand |
| `docs/` | The documentation, one Markdown page for each subject |
| `videos.html` | The films |
| `_data/docs.json` | The documentation's side list |
| `_layouts/`, `_includes/`, `assets/` | The one header, footer, look and script that every page shares |
| `images/gallery/`, `clips/`, `demo/` | Pictures and videos |
| `moved/` | Redirects that keep old addresses working |
| `tools/check_site.py` | Checks links, anchors, labels, file sizes and private detail |

## Change a page

1. Work in a branch. Edit a page in `docs/`, or add one and list it in `_data/docs.json`.
2. To change the home page's features, edit `_data/features.json` and run `python3 tools/build_site.py`.
3. Run `python3 tools/check_site.py`.
4. Open a pull request. GitHub Pages publishes `main` a few minutes after it merges.

## Rules

- **Check it in the app first.** Write what CRAFT does now, in the words its screens use.
- **Label what is not there yet.** Built works in CRAFT today. Preview works in the demo build. Next is planned. Change the label when the feature ships, in the features page, the subject's page, the gallery and `_data/features.json`.
- **One answer in one place.** Link to the page that says it.
- **Plain, short sentences.** One `#` title for each page, then `##` sections.
- **Nothing private.** No addresses, accounts, keys, real people, file paths or issue numbers, and no weakness that is not fixed. The repository and its history are public.
- **Pictures** come from made-up data, 1400 pixels wide, as JPEG, with alt text that says what they show.
- **Keep old addresses.** When a page moves, add a file to `moved/`.

## Videos

Use MP4 (H.264 and AAC) with the index at the front, and a JPEG poster:

```
ffmpeg -i in.mp4 -c copy -movflags +faststart out.mp4
```

Keep each file under 100 MB. Replace videos rarely, since the history keeps every copy. `tools/make_clips.py` cuts the home page's clips.

## License

CRAFT is not open source. Copyright (c) 2026 Marc Etienne Chedore (mchdeore). All rights reserved. See [LICENSE](LICENSE).
