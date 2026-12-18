import sys, os, subprocess
sys.path.insert(0, "sleepy"); import build
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from kokoro_onnx import Kokoro
EP = "sleepy/episodes/viking-winter"; W = EP + "/work"; O = EP + "/out"
TEXT = """In 2014, a melting patch of ice on a Norwegian mountain gave something back. A wooden ski, about thirteen hundred years old.
Years later, as the ice shrank further, its partner appeared, only a few metres away.
Each ski is about a hundred and eighty-seven centimetres long, with bindings made of twisted willow twigs and leather. And both had been mended more than once.
Archaeologists think they were probably not left there on purpose. Perhaps the weather turned. Perhaps an avalanche came.
But someone, in the eighth century, looked after these skis for years, and used them to cross the snow."""
k = Kokoro("tts/kokoro.onnx", "tts/voices.bin")
wav = W + "/short.wav"
if os.path.exists(wav): os.remove(wav)
d = build.tts_chapter(k, TEXT, wav) - 0.9
print("seconds", d)
f = ImageFont.truetype(build.FONT, 100)
for i, src in enumerate(("ch6_1.jpg", "ch1_1.jpg")):
    im = Image.open(f"{EP}/images/{src}").convert("RGB")
    bg = im.resize((2276, 1280)).crop((778, 0, 1498, 1280)).filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * .45))
    bg.paste(im.resize((720, 405), Image.LANCZOS), (0, 437))
    dr = ImageDraw.Draw(bg)
    for j, line in enumerate(("VIKING SKIS FOUND", "IN MELTING ICE?")):
        w = dr.textlength(line, font=f); y = 200 + j * 105
        dr.text(((720 - w) / 2 + 3, y + 3), line, font=f, fill=(0, 0, 0)); dr.text(((720 - w) / 2, y), line, font=f, fill=(240, 205, 120))
    bg.save(f"{W}/short{i}.jpg", quality=92)
h = d / 2
subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", f"{h}", "-i", f"{W}/short0.jpg", "-loop", "1", "-t", f"{d-h}", "-i", f"{W}/short1.jpg",
  "-i", wav, "-stream_loop", "-1", "-i", f"{W}/bed.wav", "-filter_complex",
  f"[0:v][1:v]concat=n=2:v=1:a=0,format=yuv420p[v];[3:a]volume=0.10[b];[2:a][b]amix=inputs=2:duration=first:normalize=0,atrim=0:{d},loudnorm=I=-18:TP=-2[a]",
  "-map", "[v]", "-map", "[a]", "-r", "24", "-t", f"{d}", "-c:v", "libx264", "-crf", "24", "-c:a", "aac", "-b:a", "96k", "-ar", "48000", "-movflags", "+faststart", f"{O}/short.mp4"], check=True)
