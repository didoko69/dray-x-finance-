import os, sys
ENG = os.path.dirname(os.path.abspath(__file__)); EP = os.path.abspath(os.environ["EP"]); WORK = os.path.join(EP, "work")
os.makedirs(WORK, exist_ok=True)
sys.path.insert(0, ENG); sys.path.insert(0, EP)
import sys, subprocess, os

import cairocffi as cairo
from scenes import SCENES
from render import background, W, H, FPS
bg = background(); surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
out = os.path.join(WORK,"beats_mp4","999.mp4"); tmp = out + ".part.mp4"
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-threads", "1", tmp], stdin=subprocess.PIPE)
for f in range(20 * FPS):
    t = f / FPS
    cr.set_source_surface(bg); cr.paint()
    cr.push_group(); SCENES["endscreen"](cr, t, 20, {}, None); cr.pop_group_to_source(); cr.paint_with_alpha(min(1, t / 0.3))
    surf.flush(); ff.stdin.write(bytes(surf.get_data()))
ff.stdin.close(); ff.wait()
if ff.returncode == 0: os.replace(tmp, out)
print("end ok")
