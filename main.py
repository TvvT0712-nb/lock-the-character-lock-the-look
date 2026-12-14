"""Keep one invented character identical across every AI video shot."""

import pathlib

TEXT = """Miso original:script→shots
1 REF:front/side/back/3-4,6 faces,4 poses. Paste verbatim,never paraphrase:'Miso,same face,teal bob+fringe,amber eyes,left freckle,cream hoodie,red satchel,teal/cream/red,3-head,flat2D,clean lineart.' Vary action/place/camera.
2 SHOT:'[identity],[action+expr],[place+props],[close/med/wide+lens+angle],[lighting],style.' Neg:'new face/hair/outfit,extra fingers,morph,text,watermark,photoreal,style-shift.'
3 LOCK seed/model/aspect;REF via char-ref/IP-Adapter/LoRA.7-.9 if supported;lock list:wardrobe/props/bg;approve keyframe→img2vid4-6s;match-cut,last=next first;reject drift,identity frozen.
4 VOICE:saved profile(pitch/speed/emotion fixed),1 session,≤12 words/line,.3s pauses;lip-sync final audio,check mouths;ambience-24dB,music-18dB ducked,SFX on action.
5 FINISH/QC:edit→upscale2x→24/30fps interp→deflicker/denoise;inpaint hands/eyes from REF;1080x1920/1920x1080 H.264CRF18 AAC192k.
FIX drift:ref↑motion↓|outfit:identity+neg|flicker:seed/shorten|lips:re-time audio."""


def sections():
    """Split the recipe into its numbered blocks for quick scanning."""
    return [block for block in TEXT.splitlines() if block.strip()]


def identity_block():
    """Pull the quoted identity sentence out of the reference block."""
    start = TEXT.index("'Miso")
    end = TEXT.index(".'", start) + 2
    return TEXT[start:end]


def checklist():
    """Name each production stage the recipe walks a creator through."""
    return ["reference", "shot", "lock", "voice", "finish", "fix"]


def gate(text):
    """Accept only non-blank UTF-8 within the 1000 character ceiling."""
    if not isinstance(text, str) or not text.strip():
        raise ValueError("blank entry")
    if len(text) > 1000:
        raise ValueError("too long")
    text.encode("utf-8")
    return text


def emit(path):
    target = pathlib.Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(gate(TEXT), encoding="utf-8")
    return target


def destination():
    grader = pathlib.Path("/output")
    if grader.is_dir():
        return grader / "entry.txt"
    return pathlib.Path(__file__).resolve().parent / "output" / "entry.txt"


ENTRY = TEXT
validate = gate
write_entry = emit
default_output = destination


def run():
    emit(destination())


main = run

if __name__ == "__main__":
    run()
