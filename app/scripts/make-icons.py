"""CI 里从 icon-512.png 生成安卓图标和启动图（仓库不存二进制图）。"""
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parents[2]
res = root / "app/android/app/src/main/res"
src = Image.open(root / "icon-512.png").convert("RGBA")

for folder, size in [("mipmap-mdpi", 48), ("mipmap-hdpi", 72),
                     ("mipmap-xhdpi", 96), ("mipmap-xxhdpi", 144),
                     ("mipmap-xxxhdpi", 192)]:
    d = res / folder
    d.mkdir(parents=True, exist_ok=True)
    img = src.resize((size, size), Image.LANCZOS)
    for name in ["ic_launcher.png", "ic_launcher_round.png",
                 "ic_launcher_foreground.png"]:
        img.save(d / name)

# 启动图：深绿底 + 居中图标
for folder, (w, h) in [("drawable", (480, 800)),
                       ("drawable-port-mdpi", (320, 480)),
                       ("drawable-port-hdpi", (480, 800)),
                       ("drawable-port-xhdpi", (720, 1280)),
                       ("drawable-port-xxhdpi", (960, 1600)),
                       ("drawable-port-xxxhdpi", (1280, 1920)),
                       ("drawable-land-mdpi", (480, 320)),
                       ("drawable-land-hdpi", (800, 480)),
                       ("drawable-land-xhdpi", (1280, 720)),
                       ("drawable-land-xxhdpi", (1600, 960)),
                       ("drawable-land-xxxhdpi", (1920, 1280))]:
    d = res / folder
    d.mkdir(parents=True, exist_ok=True)
    canvas = Image.new("RGBA", (w, h), (18, 54, 42, 255))
    side = min(w, h) // 2
    icon = src.resize((side, side), Image.LANCZOS)
    canvas.alpha_composite(icon, ((w - side) // 2, (h - side) // 2))
    canvas.convert("RGB").save(d / "splash.png")
print("icons and splash generated")
