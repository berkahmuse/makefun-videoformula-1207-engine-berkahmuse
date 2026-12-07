from pathlib import Path

ENTRY = """RUNWAY REFERENCE LOCK
Sheet: Midjourney --cref hero.png --cw 100 --seed 731 Milo turnaround (front/profile/expressions): 'small orange tabby, huge green eyes, blue knitted scarf, Pixar-style 3D'. Freeze hero.png+seed; paste phrase verbatim always.
Template: @Milo [action, place] + '9:16, 1080x1920, 24fps, Pixar 3D, soft warm light, gentle rain, slow push-in, smooth motion, no text'; negative: scarfless, eye-color change, extra paws, flicker.
Workflow: Runway Gen-4 References, Milo ref weight high, 5s takes, seed 731, motion brush on rain/lantern only; extend matching take's last frame into next scene; upscale.
Sound: ElevenLabs one Milo voice ID all scenes; rain loop -20dB, one piano motif reused, same mix.
Scenes: 1 Milo pads through drizzle past dark lantern. 2 Lantern flares gold, rain sparkles, Milo looks up. 3 Friends join under big umbrella, lantern glow shared.
Carry-over: hero ref+seed+voice+last frame never change; only action/light line changes.
"""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
