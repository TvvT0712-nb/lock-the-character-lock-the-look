"""Write one reusable character-consistency AI video formula.

The competition gate accepts UTF-8 text of 1 to 1000 characters at
/output/entry.txt. The formula is a fixed, deterministic string: no
inputs, no network, no randomness, standard library only.
"""

import pathlib

ENTRY = """Miso original:script→shots
1 REF:front/side/back/3-4,6 faces,4 poses. Paste verbatim,never paraphrase:'Miso,same face,teal bob+fringe,amber eyes,left freckle,cream hoodie,red satchel,teal/cream/red,3-head,flat2D,clean lineart.' Vary action/place/camera.
2 SHOT:'[identity],[action+expr],[place+props],[close/med/wide+lens+angle],[lighting],style.' Neg:'new face/hair/outfit,extra fingers,morph,text,watermark,photoreal,style-shift.'
3 LOCK seed/model/aspect;REF via char-ref/IP-Adapter/LoRA.7-.9 if supported;lock list:wardrobe/props/bg;approve keyframe→img2vid4-6s;match-cut,last=next first;reject drift,identity frozen.
4 VOICE:saved profile(pitch/speed/emotion fixed),1 session,≤12 words/line,.3s pauses;lip-sync final audio,check mouths;ambience-24dB,music-18dB ducked,SFX on action.
5 FINISH/QC:edit→upscale2x→24/30fps interp→deflicker/denoise;inpaint hands/eyes from REF;1080x1920/1920x1080 H.264CRF18 AAC192k.
FIX drift:ref↑motion↓|outfit:identity+neg|flicker:seed/shorten|lips:re-time audio."""


def validate(text):
    """Return text if it passes the published gate, else raise."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("entry must be non-blank text")
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1..1000 characters")
    text.encode("utf-8")
    return text


def write_entry(path):
    """Write the validated formula to path, creating parent folders."""
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(validate(ENTRY), encoding="utf-8")
    return path


def default_output():
    """Grader path when /output exists, else a local output folder."""
    grader_dir = pathlib.Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    return pathlib.Path(__file__).resolve().parent / "output" / "entry.txt"


def formula():
    """Serve the consistency recipe once it clears the length gate."""
    return validate(ENTRY)


def main():
    write_entry(default_output())


if __name__ == "__main__":
    main()
