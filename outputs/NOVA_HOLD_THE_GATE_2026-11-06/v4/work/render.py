from pathlib import Path
import subprocess

from imageio_ffmpeg import get_ffmpeg_exe

root = Path(__file__).resolve().parents[2]
video = root / "v2" / "action_plate.mp4"
audio = root / "v3" / "FUNNY_NOVA_HOLD_THE_GATE_V3.mp4"
logo = root / "logo" / "FUNNY_NOVA_EDITORIAL_BLACK.png"
output = root / "v4" / "FUNNY_NOVA_HOLD_THE_GATE_V4.mp4"
filters = (
    "[2:v]scale=-2:850,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black,"
    "format=rgba,fade=t=out:st=1.8:d=0.4:alpha=1[title];"
    "[0:v][title]overlay=0:0:enable='lt(t,2.2)'[v]"
)
subprocess.run([
    get_ffmpeg_exe(), "-y", "-v", "error",
    "-i", str(video), "-i", str(audio), "-loop", "1", "-i", str(logo),
    "-filter_complex", filters, "-map", "[v]", "-map", "1:a:0",
    "-t", "30", "-r", "24", "-c:v", "libx264", "-preset", "fast",
    "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "copy",
    "-movflags", "+faststart", str(output),
], check=True)
