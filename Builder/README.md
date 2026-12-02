# GitBook-style static site builder

    pip install -r requirements.txt
    python build.py --input ../wiki-repo --output dist \
        --config examples/site.yml --ignore-file examples/.siteignore \
        --base-url https://USER.github.io/REPO --serve

Put `site.yml` and `.siteignore` in the wiki repo root (then omit those two flags).
`.siteignore`: `hide: dir/` keeps pages out of sidebar/search; a bare path skips the page entirely.
Add your logo via `logo:` in site.yml. Deploy `dist/` to GitHub Pages (`.nojekyll` is included).
Theme fonts: Inter and IBM Plex Mono (SIL OFL); icons: Phosphor (MIT).
