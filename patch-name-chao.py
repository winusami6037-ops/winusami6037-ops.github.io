import pathlib
p=pathlib.Path("frontend/src/pages/UltronPage.tsx")
s=p.read_text(encoding="utf-8")
s=s.replace("Your name is Ultron:", "Your name is Chao (ちゃお):")
s=s.replace("say exactly: I am Ultron,", "say exactly: I am Chao,")
s=s.replace("`I am Ultron,", "`I am Chao,")
s=s.replace("U·L·T·R·O·N", "C·H·A·O")
p.write_text(s,encoding="utf-8")
print("Name changed to Chao")
