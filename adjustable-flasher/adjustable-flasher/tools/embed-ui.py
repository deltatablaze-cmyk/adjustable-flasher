#!/usr/bin/env python3
"""Tanam preview-ui.html ke src/main.cpp sebagai gzip (jauh lebih ringan
dikirim ESP8266 daripada HTML mentah). Jalankan setiap habis mengubah UI,
lalu salin src/main.cpp ke DeltaFlasher.ino dan compile ulang."""
import gzip, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
html = (root / "preview-ui.html").read_bytes()
gz = gzip.compress(html, compresslevel=9, mtime=0)
rows = []
for i in range(0, len(gz), 16):
    rows.append("  " + ",".join(f"0x{b:02x}" for b in gz[i:i+16]) + ",")
block = ("// BEGIN GENERATED UI GZIP (dari preview-ui.html, jangan edit manual)\n"
         f"// HTML {len(html)} byte -> gzip {len(gz)} byte\n"
         "static const uint8_t INDEX_HTML_GZ[] PROGMEM = {\n"
         + "\n".join(rows) + "\n};\n"
         "// END GENERATED UI GZIP")
cpp = root / "src" / "main.cpp"
src = cpp.read_text()
if "BEGIN GENERATED UI GZIP" in src:
    src = re.sub(r"// BEGIN GENERATED UI GZIP.*?// END GENERATED UI GZIP",
                 block, src, flags=re.S)
else:
    src, n = re.subn(r'static const char INDEX_HTML\[\] PROGMEM = R"HTML\(.*?\)HTML";',
                     block, src, flags=re.S)
    assert n == 1, "blok INDEX_HTML tidak ditemukan"
cpp.write_text(src)
print(f"UI tertanam: {len(html)} -> {len(gz)} byte gzip")
