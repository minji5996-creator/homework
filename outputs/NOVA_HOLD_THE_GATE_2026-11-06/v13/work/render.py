from pathlib import Path
import json
import subprocess

from imageio_ffmpeg import get_ffmpeg_exe
import numpy as np


work = Path(__file__).resolve().parent
root = work.parents[1]
source = root / "v10" / "FUNNY_NOVA_HOLD_THE_GATE_V10_ACTION_LIPSYNC.mp4"
ffmpeg = get_ffmpeg_exe()
rate = 48000
duration = 30
length = duration * rate
narration_start = 23.20
captions = [
    (3.70, 4.98, "They found us."),
    (5.33, 7.05, "Then we hold the gate."),
    (11.20, 12.21, "On my mark."),
    (12.34, 13.06, "Now!"),
    (16.55, 18.48, "Somebody! Help me!"),
    (23.18, 26.35, "We're NOVA, your AI companions."),
    (26.74, 29.24, "We'll chase your nightmares away!"),
]


def ass_time(seconds):
    total = round(seconds * 100)
    return f"{total//360000}:{total//6000%60:02d}:{total//100%60:02d}.{total%100:02d}"


def srt_time(seconds):
    total = round(seconds * 1000)
    return f"{total//3600000:02d}:{total//60000%60:02d}:{total//1000%60:02d},{total%1000:03d}"


ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cinema,Arial,48,&H00F6F6F6,&H00F6F6F6,&H00101010,&H70000000,0,-1,0,0,100,100,0,0,1,1.6,0.7,2,100,100,70,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for start, end, text in captions:
    ass += f"Dialogue: 0,{ass_time(start)},{ass_time(end)},Cinema,,0,0,0,,{{\\fad(65,90)}}{text}\n"
(work / "movie_subtitles.ass").write_text(ass, encoding="utf-8")
srt = "\n\n".join(
    f"{index}\n{srt_time(start)} --> {srt_time(end)}\n<i>{text}</i>"
    for index, (start, end, text) in enumerate(captions, 1)
)
(work.parent / "FUNNY_NOVA_ALL_EN_ITALIC.srt").write_text(srt+"\n", encoding="utf-8")


def decode(path, channels=2):
    data = subprocess.check_output([
        ffmpeg, "-v", "error", "-i", str(path), "-ac", str(channels),
        "-ar", str(rate), "-f", "f32le", "pipe:1",
    ])
    return np.frombuffer(data, dtype=np.float32).reshape(-1, channels).copy()


mixed = decode(source)[:length]
narration = subprocess.check_output([
    ffmpeg, "-v", "error", "-i", str(work / "narration_en.wav"),
    "-af", "highpass=f=100,lowpass=f=8500", "-ar", str(rate), "-ac", "1",
    "-f", "f32le", "pipe:1",
])
narration = np.frombuffer(narration, dtype=np.float32).reshape(-1, 1).copy()
narration *= min(.16 / np.sqrt(np.mean(narration**2)), .83/np.max(np.abs(narration)))
echo = np.zeros((len(narration)+round(.06*rate), 1), dtype=np.float32)
echo[:len(narration)] += narration
echo[round(.06*rate):] += narration*.08
narration = echo
time = np.arange(length)/rate
duck = np.interp(
    time, [0, 22.95, 23.15, 29.35, 29.80, 30],
    [1, 1, .25, .25, 1, 1],
)
mixed *= duck[:, None]
position = round(narration_start*rate)
assert position+len(narration) <= length
mixed[position:position+len(narration)] += narration
peak = float(np.max(np.abs(mixed)))
assert peak < .99
output = work.parent / "FUNNY_NOVA_HOLD_THE_GATE_V13_ALL_ENGLISH.mp4"
subprocess.run([
    ffmpeg, "-y", "-v", "warning", "-i", str(source),
    "-f", "f32le", "-ar", str(rate), "-ac", "2", "-i", "pipe:0",
    "-map", "0:v:0", "-map", "1:a:0", "-vf", "ass=movie_subtitles.ass:fontsdir=fonts",
    "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "256k", "-t", str(duration), "-movflags", "+faststart", str(output),
], input=mixed.astype("<f4").tobytes(), cwd=work, check=True)
subprocess.run([ffmpeg, "-v", "error", "-xerror", "-i", str(output), "-f", "null", "-"], check=True)
(work / "render_review.json").write_text(json.dumps({
    "narration_start": narration_start, "narration_end": narration_start+len(narration)/rate,
    "narration_text": "We're NOVA, your AI companions. We'll chase your nightmares away!",
    "subtitle_language": "English", "font": "Arial Italic", "font_size": 48,
    "captions": captions, "peak": peak, "output": str(output),
}, ensure_ascii=False, indent=2), encoding="utf-8")
print(output, flush=True)
