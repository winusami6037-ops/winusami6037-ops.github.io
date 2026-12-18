# OpenUltron voice mode: add Japanese (ja-JP)
# Run from the OpenUltron folder:  uv run python patch-ja.py
# Then rebuild:  cd frontend ; npm.cmd run build ; cd ..
# Then restart Ultron, open Voice mode settings, choose:
#   Language you speak = Japanese
#   Voice engine = Instant (browser neural voices)
import pathlib, sys

p = pathlib.Path("frontend/src/pages/UltronPage.tsx")
if not p.exists():
    sys.exit("UltronPage.tsx not found. Run this inside the OpenUltron folder.")
s = p.read_text(encoding="utf-8")
reps = [
 ("lang: 'en-IN' | 'en-GB' | 'en-US' | 'hi-IN';",
  "lang: 'en-IN' | 'en-GB' | 'en-US' | 'hi-IN' | 'ja-JP';"),
 ("  const language =\n    s.lang === 'hi-IN'",
  "  const language =\n    s.lang === 'ja-JP'\n      ? 'Reply in simple spoken Japanese. Never reply in English.'\n      : s.lang === 'hi-IN'"),
 (r"const hindi = /[\u0900-\u097f]/.test(text);",
  "const hindi = /[\\u0900-\\u097f]/.test(text);\n        const japanese = /[\\u3040-\\u30ff\\u4e00-\\u9fff]/.test(text);"),
 ("const v = hindi ? speechSynthesis.getVoices().find((x) => x.lang === 'hi-IN') : pickBrowserVoice(s.browserVoice);",
  "const v = japanese ? speechSynthesis.getVoices().find((x) => x.lang === 'ja-JP') : hindi ? speechSynthesis.getVoices().find((x) => x.lang === 'hi-IN') : pickBrowserVoice(s.browserVoice);"),
 ("if (hindi) u.lang = 'hi-IN';",
  "if (japanese) u.lang = 'ja-JP'; else if (hindi) u.lang = 'hi-IN';"),
 ('<option value="hi-IN">Hindi (Ultron replies in Hindi)</option>',
  '<option value="hi-IN">Hindi (Ultron replies in Hindi)</option>\n                <option value="ja-JP">Japanese (Ultron replies in Japanese)</option>'),
]
for a, b in reps:
    if a not in s:
        sys.exit(f"Pattern not found (already patched?): {a[:60]}")
    s = s.replace(a, b, 1)
p.write_text(s, encoding="utf-8")
print("Japanese patch applied. Now: cd frontend ; npm.cmd run build ; cd ..")
