import os
import subprocess
from PIL import Image, ImageDraw, ImageFont

os.makedirs("output", exist_ok=True)

W, H = 1080, 1920
background = (255, 239, 213)
text_color = (70, 40, 90)

story = [
    "ఒక అడవిలో ఒక సింహం ఉండేది.",
    "అది అన్ని జంతువులను భయపెట్టేది.",
    "ఒక చిన్న కుందేలు ఒక ఉపాయం ఆలోచించింది.",
    "కుందేలు సింహాన్ని బావి దగ్గరకు తీసుకెళ్లింది.",
    "సింహం తన ప్రతిబింబాన్ని చూసి భయపడింది.",
    "జంతువులన్నీ సంతోషంగా జీవించాయి!"
]

font_path = "/usr/share/fonts/truetype/noto/NotoSansTelugu-Regular.ttf"

for i, sentence in enumerate(story):
    img = Image.new("RGB", (W, H), background)
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(font_path, 58)

    draw.text((100, 250), "Candy AI", fill=(200, 80, 100),
              font=ImageFont.truetype(font_path, 70))

    draw.multiline_text((100, 750), sentence, fill=text_color,
                        font=font, spacing=35)

    img.save(f"output/scene_{i:02d}.png")

with open("output/list.txt", "w") as f:
    for i in range(len(story)):
        f.write(f"file 'scene_{i:02d}.png'\n")
        f.write("duration 5\n")

    f.write(f"file 'scene_{len(story)-1:02d}.png'\n")

subprocess.run([
    "ffmpeg", "-y",
    "-f", "concat",
    "-safe", "0",
    "-i", "list.txt",
    "-vf", "scale=1080:1920,format=yuv420p",
    "-r", "30",
    "-c:v", "libx264",
    "candy_ai_short.mp4"
], check=True, cwd="output")

print("Candy AI video created successfully!")
