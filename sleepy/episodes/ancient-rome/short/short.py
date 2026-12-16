import sys, os, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, "sleepy"); import build
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from kokoro_onnx import Kokoro
EP = "sleepy/episodes/ancient-rome"; W = EP + "/work"; O = EP + "/out"
TEXT = """How did an ordinary Roman get clean without soap? In the afternoon you walk to the public baths, where the fee is small on purpose.
You sit in the warm room, then sink into the hot one, heated by a furnace whose air runs beneath the floor.
Then you rub yourself with oil, and scrape it all away again, along with the dust, the soot and the sweat, using a curved metal tool called a strigil.
A friend does your back, and you do his. Last comes the cold plunge. You stand at the edge, and consider it for longer than is strictly necessary."""
k = Kokoro("tts/kokoro.onnx", "tts/voices.bin")
wav = W + "/short.wav"
if os.path.exists(wav): os.remove(wav)
d = build.tts_chapter(k, TEXT, wav) - 0.9
print("seconds", d)
f = ImageFont.truetype(build.FONT, 100)
for i, src in enumerate(("ch7_1.jpg", "ch7_2.jpg")):
    im = Image.open(f"{EP}/images/{src}").convert("RGB")
    bg = im.resize((2276, 1280)).crop((778, 0, 1498, 1280)).filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * .45))
    bg.paste(im.resize((720, 405), Image.LANCZOS), (0, 437))
    dr = ImageDraw.Draw(bg)
    for j, line in enumerate(("HOW ROMANS WASHED", "WITHOUT SOAP?")):
        w = dr.textlength(line, font=f); y = 200 + j * 105
        dr.text(((720 - w) / 2 + 3, y + 3), line, font=f, fill=(0, 0, 0)); dr.text(((720 - w) / 2, y), line, font=f, fill=(240, 205, 120))
    bg.save(f"{W}/short{i}.jpg", quality=92)
h = d / 2
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{h}", "-i", f"{W}/short0.jpg", "-loop", "1", "-t", f"{d-h}", "-i", f"{W}/short1.jpg",
  "-i", wav, "-stream_loop", "-1", "-i", f"{W}/bed.wav", "-filter_complex",
  f"[0:v][1:v]concat=n=2:v=1:a=0,format=yuv420p[v];[3:a]volume=0.10[b];[2:a][b]amix=inputs=2:duration=first:normalize=0,atrim=0:{d},loudnorm=I=-18:TP=-2[a]",
  "-map", "[v]", "-map", "[a]", "-r", "24", "-t", f"{d}", "-c:v", "libx264", "-crf", "24", "-c:a", "aac", "-b:a", "96k", "-ar", "48000", "-movflags", "+faststart", f"{O}/short.mp4"], check=True)
