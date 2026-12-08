# Image prompts (9:16 vertical, e.g. 1024x1536) — save as scenes/scene1.jpg … scene5.jpg

CHARACTER (paste into every prompt, unchanged):
a 25-year-old Thai man, short black hair, warm tan skin, friendly round face, small mole on left cheek, wearing red swim shorts

STYLE (paste at the end of every prompt):
photorealistic, cinematic travel-commercial look, natural colors, sharp focus, joyful positive mood, vertical 9:16

1. [CHARACTER] swimming freestyle in crystal-clear turquoise sea at golden morning light, determined funny tired expression, splashing water, distant sandy beach with colorful umbrellas and Pattaya skyline on the horizon. [STYLE]
2. [CHARACTER] chest-deep in shallow water near shore, wide-eyed amazed expression, looking at the bustling Pattaya beach and hotel skyline behind him, sunlit water droplets. [STYLE]
3. Wide view of a busy Pattaya beach: crowds of happy tourists, colorful beach umbrellas, jet skis, green coconut palms, blue sky, [CHARACTER] walking up the sand smiling in the foreground. [STYLE]
4. Pattaya beach road at golden-hour evening: street stalls with grilled seafood, fresh tropical fruit, steam rising, lush flowering trees, string lights, happy crowds, [CHARACTER] holding a skewer of grilled prawns with delighted face. [STYLE]
5. Close-up of [CHARACTER] with a huge happy smile looking at camera, wet hair, sunset glow, Pattaya beach and city lights blurred behind. [STYLE]

Then: python3 build.py scenes hello-pattaya-tiktok.mp4

---
# Animating the scenes (image-to-video)
Upload scenes_v2/sceneN.jpg as the FIRST FRAME in an image-to-video tool (Veo, Kling, Seedance/Dreamina, Runway, Wan...).
Vertical 9:16, 3–5 seconds each, NO audio needed (build.py adds music + captions). Save as scenes_v2/sceneN.mp4,
then run:  python3 build.py scenes_v2 hello-pattaya-tiktok-animated.mp4   (mp4 wins over jpg; mix is fine)

Motion prompts:
1. The man swims freestyle toward the beach, arms stroking, water splashing, gentle waves moving, camera glides alongside him.
2. The man stands up in shallow water, eyes widening, wipes water from his face and turns to look at the busy Pattaya beach; water droplets fall.
3. The man walks up the sand smiling; tourists walk past behind him, a jet ski speeds across the water, palm leaves sway in the wind.
4. The man lifts the grilled prawn skewer, sniffs it and grins; steam rises from the grill, crowds move through the market, string lights twinkle.
5. The man laughs, shakes wet hair and looks into the camera; sunset light glows, waves and distant city lights shimmer.
