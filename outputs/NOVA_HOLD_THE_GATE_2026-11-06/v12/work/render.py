from pathlib import Path
import subprocess

from imageio_ffmpeg import get_ffmpeg_exe


work = Path(__file__).resolve().parent
root = work.parents[1]
picture = root / "v10" / "FUNNY_NOVA_HOLD_THE_GATE_V10_ACTION_LIPSYNC.mp4"
sound = root / "v11" / "FUNNY_NOVA_HOLD_THE_GATE_V11_KO_SUB_AD_NARRATION.mp4"
captions = [
    (3.70, 4.98, "They found us."),
    (5.33, 7.05, "Then we hold the gate."),
    (11.20, 12.21, "On my mark."),
    (12.34, 13.06, "Now!"),
    (16.55, 18.48, "Somebody! Help me!"),
    (23.68, 26.42, "We're NOVA, your AI companions."),
    (26.85, 29.18, "We'll chase your nightmares away!"),
]


def timecode(seconds, subtitle_format):
    scale = 100 if subtitle_format == "ass" else 1000
    total = round(seconds * scale)
    hours = total // (3600*scale)
    minutes = total // (60*scale) % 60
    secs = total // scale % 60
    fraction = total % scale
    if subtitle_format == "ass":
        return f"{hours}:{minutes:02d}:{secs:02d}.{fraction:02d}"
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{fraction:03d}"


header = """[Script Info]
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
ass = header + "".join(
    f"Dialogue: 0,{timecode(start,'ass')},{timecode(end,'ass')},Cinema,,0,0,0,,{{\\fad(65,90)}}{text}\n"
    for start, end, text in captions
)
(work / "movie_en_italic.ass").write_text(ass, encoding="utf-8")
srt = "\n\n".join(
    f"{index}\n{timecode(start,'srt')} --> {timecode(end,'srt')}\n<i>{text}</i>"
    for index, (start, end, text) in enumerate(captions, 1)
)
(work.parent / "FUNNY_NOVA_EN_ITALIC.srt").write_text(srt+"\n", encoding="utf-8")
output = work.parent / "FUNNY_NOVA_HOLD_THE_GATE_V12_EN_ITALIC.mp4"
ffmpeg = get_ffmpeg_exe()
subprocess.run([
    ffmpeg, "-y", "-v", "warning", "-i", str(picture), "-i", str(sound),
    "-map", "0:v:0", "-map", "1:a:0",
    "-vf", "ass=movie_en_italic.ass:fontsdir=fonts",
    "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
    "-c:a", "copy", "-t", "30", "-movflags", "+faststart", str(output),
], cwd=work, check=True)
subprocess.run([ffmpeg, "-v", "error", "-xerror", "-i", str(output), "-f", "null", "-"], check=True)
print(output)
