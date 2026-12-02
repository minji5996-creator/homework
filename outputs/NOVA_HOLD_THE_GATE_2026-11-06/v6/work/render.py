from pathlib import Path
import subprocess

from imageio_ffmpeg import get_ffmpeg_exe


work = Path(__file__).resolve().parent
root = work.parents[1]
original = root / "v2" / "action_plate.mp4"
previous = root / "v5" / "FUNNY_NOVA_HOLD_THE_GATE_V5_MINT_PANIC.mp4"
logo = work / "FUNNY_NOVA_approved.png"
output = work.parent / "FUNNY_NOVA_HOLD_THE_GATE_V6_LOGO_FADE.mp4"
filters = (
    "[0:v]trim=start=0:end=3,setpts=PTS-STARTPTS[first];"
    "[1:v]trim=start=3:end=30,setpts=PTS-STARTPTS[rest];"
    "[first][rest]concat=n=2:v=1:a=0[base];"
    "[2:v]format=rgba,colorkey=0x000000:0.08:0.03,"
    "geq=r='r(X,Y)':g='g(X,Y)':b='b(X,Y)':"
    "a='if(lte(pow((X-584)/154,2)+pow((Y-792)/154,2),1),255,alpha(X,Y))',"
    "scale=900:-2,format=rgba,"
    "fade=t=in:st=0:d=0.18:alpha=1,"
    "fade=t=out:st=1.6:d=1.0:alpha=1[logo];"
    "[base][logo]overlay=(W-w)/2:(H-h)/2:eof_action=pass[v]"
)
subprocess.run([
    get_ffmpeg_exe(), "-y", "-v", "error", "-i", str(original),
    "-i", str(previous), "-loop", "1", "-framerate", "24", "-t", "2.7", "-i", str(logo),
    "-filter_complex", filters, "-map", "[v]", "-map", "1:a:0",
    "-t", "30", "-r", "24", "-c:v", "libx264", "-preset", "fast", "-crf", "16",
    "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", str(output),
], check=True)
