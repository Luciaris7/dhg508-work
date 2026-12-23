# Week 7 · How much of a ship could a lookout identify?

The object is the starboard watch station of the *SS Californian*, around 00:20 on 15 April 1912. This reconstruction uses the bridge model preserved in the subsequent simulation. The two images below were made for this reconstruction.

| Text prompt alone | Evidence-guided Blender render |
| --- | --- |
| ![Officer sees a distinct liner and two rockets](prompt-only.png) | ![A masthead light, red light and glare at the right of the watch station](watch.jpg) |

**What changes?** The left image makes the encounter look settled. A liner’s profile, funnels and two rising rockets invite instant recognition. It gives no time within the night. The right image fixes one earlier moment. Gibson described a masthead light, a red light seen with glasses and a glare aft, on the starboard beam. The glass-assisted detail is enlarged here. A viewer can point to lights yet still hesitate to name the vessel.

**Sources.** [Gibson, questions 7424–7443 and 7455](../week8/sources/processed/tip-day7-extracts.txt) locates the watch and records a mistaken interpretation of flickering. [British inquiry, §V, lines 3430–3449](../week3&4/sources/raw/british-inquiry-1912-loss-of-steamship-titanic.txt#L3430-L3449) recounts the light and subsequent rocket reports. Line 3556 describes a clear night and smooth sea. The minutes and report share testimony, so agreement here is not independent corroboration.

**What remains invented?** Neither source locates each bolt, gives a camera angle, or establishes the officer’s exact pose. The first image invents a bright lantern and a framed view. The second inherits approximate deck geometry and makes flat angular ice, a stylised officer and enlarged lights. The red lamp at the model’s compressed range is an optical cue. Do not use these pixels to estimate distance. Two tools and two compositions changed together, so this is a comparison of interpretations, not a controlled test of a generator.

## Model and use

[Blender model](../week8/scene/renders/bridge.blend) · [GLB](../week8/scene/renders/bridge.glb) · [Exterior](../week8/scene/renders/still_exterior.jpg) · [Chart room](../week8/scene/renders/still_chart_room.jpg) · [Model code](../week8/scene/build_bridge.py) · [Simulation screenshot](../week8/shots/01-opening.jpg)

[Enter the Week 8 scene](https://rawcdn.githack.com/Luciaris7/dhg508-work/e7a9c21787cb7c127a9a885c6a30e7b1e1221740/week8/play.html) · [Inspect the simulation](../week8/README.md)

The simulation uses panoramas and hotspot directions rendered from this scene. It does not load the GLB at runtime. The new study uses the same geometry with an independent eye-level camera and explicit light positions.

## Reproduction and cost

- ChatGPT Image generated the left image in one request. Exact prompt below. No reference image was attached.
- Codex translated the testimony into the light and camera parameters in [render_watch.py](render_watch.py). Run `blender --background --factory-startup --python week7/render_watch.py` from the repository root. Blender 5.2.2 LTS, Cycles CPU, 24 samples, 1280 × 720.
- The practical difficulty is visibility. Tiny lights disappear against the horizon at this scale. The script compresses the range to 380 scene units and increases the apparent size. The comparison checks direction and which lights appear, with no claim of photometric accuracy.
- Local rendering incurred no API charge. The ChatGPT image tool returned no separate price or receipt. No paid third-party generation service was commissioned.

> A view from the bridge of the SS Californian on the night the Titanic sank. Show the view of a watch officer looking out to sea. Wide landscape format, realistic digital reconstruction, no labels or captions.

[Questions](questions.md) · [Detailed evidence classification](../week8/research/parts-table.md)
