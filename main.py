"""Lock the Character, Lock the Look: writes one reusable AI video formula."""
import os

FORMULA = """LOCK PIKO (orig. chibi teal fox-bot) formula
1 SHEET front/side/back/3-4+6 expr+mouths. Anchors verbatim: head:body1:1.6, amber eyes, cream muzzle/belly, navy scarf, brass bell; teal#1FA8A0/cream#FFF3D6/navy#1B2A5B. Never change face/tuft/outfit/proportions.
2 CONTINUITY fixed seed+reference image or LoRA/adapter0.7-0.9; img2vid from keyframe; same wardrobe/props/bg; cut on action, match eyeline, last frame=next first.
3 TEMPLATE [anchors]+[action/pose/expression]+[camera size/lens/move]+[lighting]+[soft3D outline]; Negative: extra limbs,morph,outfit-change,text,flicker. 1 action/3-5s.
4 SOUND one voice profile(bright,pitch+2,150wpm) always; dialogue first, lip-sync visemes, 0.3s pauses; ambience-24dB, music-18dB ducked, SFX on action only.
5 FINISH reject drift, inpaint, deflicker, interpolate24fps, upscale2x last; export1920x1080 H.264/16Mbps AAC320k -14LUFS.
FIX drift:ref up,motion down|outfit:restate anchors|voice:same profile/seed|flicker:lower CFG|lip-sync:short line,frontal."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(FORMULA)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(FORMULA)


if __name__ == "__main__":
    main()
