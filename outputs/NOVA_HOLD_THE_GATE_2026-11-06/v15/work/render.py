from pathlib import Path
import json
import subprocess

import numpy as np
from imageio_ffmpeg import get_ffmpeg_exe


work = Path(__file__).resolve().parent
root = work.parents[1]
project = root.parents[1]
source = root / "v13" / "FUNNY_NOVA_HOLD_THE_GATE_V13_ALL_ENGLISH.mp4"
logo = project / "SVG" / "COSMIC_DOT_white.png"
ffmpeg = get_ffmpeg_exe()
rate = 48000
raw = subprocess.check_output([
    ffmpeg, "-v", "error", "-i", str(source),
    "-ac", "2", "-ar", str(rate), "-f", "f32le", "pipe:1",
])
audio = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()[:30*rate]

# A short original impact lands with the first logo frame.
time = np.arange(round(.65*rate))/rate
phase = 2*np.pi*(40*time + (105-40)*.055*(1-np.exp(-time/.055)))
attack = np.minimum(time/.003, 1)
body = np.sin(phase)*np.exp(-time*10)*attack
sub = np.sin(2*np.pi*43*time)*np.exp(-time*8)*attack
rng = np.random.default_rng(14)
noise = rng.normal(0, 1, len(time))
air = (noise-np.roll(noise, 1))*np.exp(-time*35)*attack
impact = .35*body+.16*sub+.035*air
impact[-480:] *= np.linspace(1, 0, 480)
audio[29*rate:29*rate+len(impact)] += impact[:, None]
assert np.max(np.abs(audio[29*rate:])) < .95

filters = (
    "[0:v]trim=end_frame=696,setpts=PTS-STARTPTS[body];"
    "[1:v]setpts=PTS-STARTPTS,"
    "scale=w='trunc(720*(1+0.22*exp(-22*t)*cos(26*t))/2)*2':h=-2:eval=frame,"
    "format=rgba[logo];"
    "[2:v][logo]overlay=(W-w)/2:(H-h)/2:shortest=1,"
    "trim=end_frame=24,setpts=PTS-STARTPTS[card];"
    "[body][card]concat=n=2:v=1:a=0,fps=24,"
    "tpad=stop_mode=clone:stop_duration=0.1,trim=duration=30[v]"
)
output = work.parent / "FUNNY_NOVA_HOLD_THE_GATE_V15_SMALL_COSMIC_DOT_END.mp4"
subprocess.run([
    ffmpeg, "-y", "-v", "error", "-i", str(source),
    "-loop", "1", "-framerate", "24", "-t", "1", "-i", str(logo),
    "-f", "lavfi", "-i", "color=c=black:s=1920x1080:r=24:d=1",
    "-f", "f32le", "-ar", str(rate), "-ac", "2", "-i", "pipe:0",
    "-filter_complex", filters, "-map", "[v]", "-map", "3:a:0",
    "-t", "30", "-r", "24", "-c:v", "libx264", "-preset", "fast",
    "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k",
    "-movflags", "+faststart", str(output),
], input=audio.astype("<f4").tobytes(), check=True)
subprocess.run([ffmpeg, "-v", "error", "-xerror", "-i", str(output), "-f", "null", "-"], check=True)
(work / "ending_review.json").write_text(json.dumps({
    "logo_source": str(logo), "ending_start": 29, "ending_duration": 1,
    "duration": 30, "impact": "Original synthesized short bass impact",
    "output": str(output),
}, indent=2), encoding="utf-8")
print(output)

