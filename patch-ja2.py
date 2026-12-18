import pathlib, sys
p = pathlib.Path("frontend/src/pages/UltronPage.tsx")
s = p.read_text(encoding="utf-8")
reps = [
 (".filter((v) => /^en/i.test(v.lang))", ".filter((v) => /^(en|ja)/i.test(v.lang))"),
 ("speechSynthesis.getVoices().find((x) => x.lang === 'ja-JP')", "speechSynthesis.getVoices().find((x) => /^ja/i.test(x.lang))"),
]
for a,b in reps:
    if a not in s:
        print("skip", a[:40]); continue
    s = s.replace(a,b,1)
p.write_text(s, encoding="utf-8")
print("Japanese voice list patch applied")
