#!/usr/bin/env python3
"""Baut index.html aus index.template.html + music.json (Daten werden eingebettet,
damit die Seite ohne Server per Doppelklick funktioniert)."""

import json
import pathlib

ROOT = pathlib.Path(__file__).parent
data = json.loads((ROOT / "music.json").read_text(encoding="utf-8"))
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
# darf das umschliessende <script> nicht beenden
payload = payload.replace("</", "<\\/")

html = (ROOT / "index.template.html").read_text(encoding="utf-8")
assert "__DATA__" in html, "Platzhalter __DATA__ fehlt im Template"
(ROOT / "index.html").write_text(html.replace("__DATA__", payload), encoding="utf-8")

print(f"index.html geschrieben – {len(data['events'])} Events, "
      f"{len(data['genreDescriptions'])} Genre-Definitionen")
