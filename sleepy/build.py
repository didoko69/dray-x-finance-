"""Build a Sleepy History Hour episode.
python3 build.py <episode_dir>
episode_dir/script.json:
{"title": "...", "thumb": ["LINE 1", "LINE 2"], "thumb_scene": {scene spec},
 "description_intro": "2-3 calm sentences", "tags": [...],
 "chapters": [{"title": "...", "scene": {scene spec}, "text": "paragraphs of narration..."}]}
Outputs in episode_dir/out/: video.mp4 (720p, small), thumbnail.jpg, package.json
"""
import sys, os, json, re, subprocess, math, glob
import numpy as np, soundfile as sf, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import scenes

VOICE, SPEED, LANG, SR = "bm_george", 0.86, "en-gb", 24000
FONT = os.path.join(ROOT, "fonts", "BebasNeue-Regular.ttf")


def run(cmd):
    subprocess.run(cmd, shell=True, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def sentences(text):
    text = re.sub(r"\s+", " ", text.strip())
    parts = re.split(r"(?<=[.!?])\s+", text)
    out, buf = [], ""
    for p in parts:                       # join very short bits, split very long ones on commas
        buf = (buf + " " + p).strip()
        if len(buf) > 40:
            out.append(buf); buf = ""
    if buf:
        out.append(buf)
    return out


def tts_chapter(k, text, path):
    if os.path.exists(path):
        return sf.info(path).duration
    chunks = []
    for para in [p for p in text.split("\n") if p.strip()]:
        for s in sentences(para):
            a, sr = k.create(s, voice=VOICE, speed=SPEED, lang=LANG)
            chunks.append(a.astype(np.float32)); chunks.append(np.zeros(int(0.75 * SR), np.float32))
        chunks.append(np.zeros(int(1.2 * SR), np.float32))   # paragraph pause
    audio = np.concatenate(chunks)
    sf.write(path, audio, SR)
    return len(audio) / SR


def bed(path, seconds=60):
    """60 s seamless calm bed: soft rain-like pink noise + slow warm drone."""
    rng = np.random.default_rng(7)
    n = seconds * SR
    white = rng.normal(0, 1, n).astype(np.float32)
    f = np.fft.rfft(white); fr = np.fft.rfftfreq(n, 1 / SR)
    f[1:] /= np.sqrt(fr[1:]); f[fr > 2500] *= 0.15; f[fr < 80] *= 0.2
    noise = np.fft.irfft(f, n); noise /= np.abs(noise).max()
    t = np.arange(n) / SR
    drone = sum(np.sin(2 * np.pi * fq * t) * a for fq, a in ((110, .5), (164.8, .3), (220, .2), (277.2, .12)))
    drone *= 0.6 + 0.4 * np.sin(2 * np.pi * t / seconds)        # one slow swell per loop (seamless)
    drone /= np.abs(drone).max()
    mix = 0.55 * noise + 0.45 * drone
    sf.write(path, (mix / np.abs(mix).max() * 0.5).astype(np.float32), SR)


def text_img(base, lines, out, sizes=(96, 60), y0=None, color=(240, 214, 160)):
    im = Image.open(base).convert("RGB"); d = ImageDraw.Draw(im, "RGBA")
    W, H = im.size
    d.rectangle([0, 0, W, H], fill=(0, 0, 0, 70))
    y = y0 if y0 is not None else H * 0.36
    for i, line in enumerate(lines):
        f = ImageFont.truetype(FONT, sizes[min(i, len(sizes) - 1)])
        w = d.textlength(line, font=f)
        d.text(((W - w) / 2 + 3, y + 3), line, font=f, fill=(0, 0, 0, 180))
        d.text(((W - w) / 2, y), line, font=f, fill=color if i == 0 else (235, 235, 235))
        y += sizes[min(i, len(sizes) - 1)] * 1.15
    im.save(out, quality=92)


def cover(src, dst, W=1280, H=720):
    im = Image.open(src).convert("RGB"); w, h = im.size; sc = max(W / w, H / h)
    im = im.resize((int(w * sc + 0.5), int(h * sc + 0.5)), Image.LANCZOS); w, h = im.size
    im.crop(((w - W) // 2, (h - H) // 2, (w - W) // 2 + W, (h - H) // 2 + H)).save(dst, quality=90)


def ts(sec):
    sec = int(sec); h, m, s = sec // 3600, sec % 3600 // 60, sec % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def main(ep):
    ep = os.path.abspath(ep)
    S = json.load(open(os.path.join(ep, "script.json")))
    work = os.path.join(ep, "work"); out = os.path.join(ep, "out")
    os.makedirs(work, exist_ok=True); os.makedirs(out, exist_ok=True)
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(ROOT, "tts", "kokoro.onnx"), os.path.join(ROOT, "tts", "voices.bin"))

    segs, starts, t = [], [], 0.0
    gap = 3.0
    for i, ch in enumerate(S["chapters"]):
        wav = os.path.join(work, f"ch{i:02d}.wav")
        dur = tts_chapter(k, ch["text"], wav)
        print(f"chapter {i+1}/{len(S['chapters'])}: {dur/60:.1f} min", flush=True)
        # real images (Google Flow) if present: images/ch<i>_<k>.jpg (i from 1); else a procedural scene
        imgs = sorted(glob.glob(os.path.join(ep, "images", f"ch{i+1}_*.jp*g")) + glob.glob(os.path.join(ep, "images", f"ch{i+1}_*.png")))
        fitted = []
        for n, src in enumerate(imgs):
            dst = os.path.join(work, f"im{i:02d}_{n:02d}.jpg"); cover(src, dst); fitted.append(dst)
        if not fitted:
            img = os.path.join(work, f"sc{i:02d}.jpg"); scenes.draw(ch["scene"], img); fitted = [img]
        img = fitted[0]
        card = os.path.join(work, f"card{i:02d}.jpg")
        lines = [S["title"].upper(), ch["title"]] if i == 0 else [ch["title"]]
        text_img(img, lines, card, sizes=(84, 54) if i == 0 else (64,))
        starts.append(t)
        segs.append((fitted, card, dur + gap, wav))
        t += dur + gap

    # audio: voice track with gaps, plus looped bed underneath
    voice = os.path.join(work, "voice.wav")
    parts = []
    for i, (_, _, d, wav) in enumerate(segs):
        a, _ = sf.read(wav, dtype="float32")
        lead = np.zeros(int((1.5 if i == 0 else 0) * SR), np.float32)
        parts += [lead, a, np.zeros(int(gap * SR), np.float32)]
    full = np.concatenate(parts); sf.write(voice, full, SR)
    total = len(full) / SR
    bedf = os.path.join(work, "bed.wav"); bed(bedf)
    mixf = os.path.join(work, "mix.m4a")
    run(f'ffmpeg -y -i {voice} -stream_loop -1 -i {bedf} -filter_complex '
        f'"[1:a]volume=0.10,atrim=0:{total:.2f}[b];[0:a][b]amix=inputs=2:duration=first:normalize=0,'
        f'afade=t=out:st={total-6:.2f}:d=6,loudnorm=I=-20:TP=-2:LRA=9" -ac 1 -ar 24000 -c:a aac -b:a 64k {mixf}')

    # video: per chapter a title card (8 s) then the plain scene; fades between chapters; 12 fps still-image encode
    lst = os.path.join(work, "list.txt"); lines = []
    for i, (imgs, card, d, _) in enumerate(segs):
        d += 1.5 if i == 0 else 0
        imgs = imgs[:max(1, int(d // 40))]   # each image at least ~40 s
        n = len(imgs); per = d / n
        for k, img in enumerate(imgs):
            seg = os.path.join(work, f"seg{i:02d}_{k:02d}.mp4")
            if k == 0:   # chapter card (8 s) dissolving into the first image
                run(f'ffmpeg -y -loop 1 -t 8 -i {card} -loop 1 -t {per-6:.2f} -i {img} -filter_complex '
                    f'"[0:v][1:v]xfade=transition=fade:duration=2:offset=6,fade=t=in:st=0:d=2,fade=t=out:st={per-2:.2f}:d=2,format=yuv420p[v]" '
                    f'-map "[v]" -r 12 -c:v libx264 -preset veryfast -tune stillimage -crf 30 -g 240 {seg}')
            else:
                run(f'ffmpeg -y -loop 1 -t {per:.2f} -i {img} -vf "fade=t=in:st=0:d=2,fade=t=out:st={per-2:.2f}:d=2,format=yuv420p" '
                    f'-r 12 -c:v libx264 -preset veryfast -tune stillimage -crf 30 -g 240 {seg}')
            lines.append(f"file '{seg}'")
    open(lst, "w").write("\n".join(lines))
    vid = os.path.join(work, "video_noaudio.mp4")
    run(f"ffmpeg -y -f concat -safe 0 -i {lst} -c copy {vid}")
    run(f"ffmpeg -y -i {vid} -i {mixf} -c:v copy -c:a copy -shortest -movflags +faststart {os.path.join(out, 'video.mp4')}")

    # thumbnail
    own = [p for p in glob.glob(os.path.join(ep, "thumbnail.*")) if p.lower().endswith((".jpg", ".jpeg", ".png"))]
    if own:      # Daniel's own thumbnail
        cover(own[0], os.path.join(out, "thumbnail.jpg"))
    else:
        th = os.path.join(work, "thumb_scene.jpg")
        first = segs[0][0][0] if glob.glob(os.path.join(ep, "images", "*")) else None
        if first: cover(first, th)
        else: scenes.draw(S.get("thumb_scene", S["chapters"][0]["scene"]), th)
        text_img(th, S["thumb"], os.path.join(out, "thumbnail.jpg"), sizes=(130, 78), y0=200)

    chapters = "\n".join(f"{ts(s if i else 0)} {c['title']}" for i, (s, c) in enumerate(zip(starts, S["chapters"])))
    desc = (S["description_intro"].strip() + "\n\n" + chapters +
            "\n\nRelax, dim the lights and drift off to calm, carefully researched stories from history. "
            "New sleep stories every week on Sleepy History Hour.\n\n#historyforsleep #sleepstory #boringhistory")
    pkg = {"title": S["title_full"] if "title_full" in S else S["title"], "description": desc, "tags": S.get("tags", []),
           "duration_min": round(total / 60, 1)}
    json.dump(pkg, open(os.path.join(out, "package.json"), "w"), indent=1)
    size = os.path.getsize(os.path.join(out, "video.mp4")) / 1e6
    print(f"DONE {total/60:.1f} min, {size:.1f} MB")


if __name__ == "__main__":
    main(sys.argv[1])
