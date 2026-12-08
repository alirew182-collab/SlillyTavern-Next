# Real 2D animation for The Lamp Keeper Returns: tools and decisions

**Goal (from Ep6 on):** real animation instead of AI-generated video and Ken Burns slideshows.

Each character is a fixed drawing (a "puppet"). A skeleton moves it every frame, and replacement drawings swap the eyes and mouth. That is the same principle as Live2D and Chinese donghua "limited animation". AI is used only to **draw** the puppets and backgrounds; it never invents motion. That is why faces don't melt and characters stay identical in every shot.

## Used in the pipeline (all local, CPU, free, commercial use allowed)

| Tool | License | Role |
|---|---|---|
| Animagine XL 4.0 + IP-Adapter-plus + Hyper-SD | OpenRAIL++ / Apache / Apache | Draws each character's puppet (one drawing per pose), replacement eyes and mouths (inpainting only inside a mask), and backgrounds with no people in them. |
| **anime-seg** (skytnt, ISNet ONNX) | Apache-2.0 | Cuts the character out of the background → a cut-out layer with alpha. |
| **DWPose / RTMPose-l wholebody** (ONNX) | Apache-2.0 | Finds 133 points per drawing: skeleton (shoulders, elbows, hands, hips, feet), 68 face points (eyes, mouth) and the hands. This is the rig. |
| `src/rig/anim.py` (our code, OpenCV) | — | Puppet animator: linear-blend skinning of a dense warp field → breathing, head turn and nod, arm gestures, weight shift, hair/sleeve/hem physics ("wind", lagging the head), blinks, lip flap from the voice track (on twos, like TV anime). |
| `src/rig/scene.py` (our code) | — | Staging: layered backgrounds with parallax, puppets with contact shadows and light matched to the scene, camera (pan / push / shake), particles. Fights use key poses + smears, speed lines, impact frames, qi trails, afterimages and hit sparks. |
| Chatterbox-Nano / Kokoro | MIT / Apache | Voices (Kokoro = the established cast). |
| faster-whisper | MIT | Voice QA. |

## Reviewed and not taken (for now)

| Tool | Why not |
|---|---|
| Talking-Head-Anime 3/4 (pkhungurn; weights CC BY 4.0) | A neural puppet for the head only (512×512 bust). Our own rig does the same and covers the whole body. A possible upgrade for close-ups. |
| Meta AnimatedDrawings (MIT) | Built for children's drawings: mocap retargeting via ARAP. It needs torchserve detectors and gives "paper" motion that doesn't fit anime. We borrowed the idea (mesh + skeleton). |
| Inochi2D (BSD) / iki (MIT, WebGL) | Live2D-style, but the rig is set up by hand in a GUI editor and there's no headless rendering. |
| Stretchy Studio, AnimeEffects, COA Tools (Blender), Godot Polygon2D | GUI editors; can't be automated on the server without a display. |
| Synfig / OpenToonz CLI, Blender (Grease Pencil) | They render, but they need hand-made rigs. Blender EEVEE needs a GPU. |
| Rhubarb Lip Sync (MIT) | Phoneme-level lip sync. The binary comes from GitHub Releases (not reachable from this environment). TV anime animates mouths by loudness anyway (3 states, on twos), which is what we do. |
| LTX-Video, Wan, AniSora, FramePack, ToonCrafter | That is AI video, which the user rejected. |

## Skills (Claude)

The user's skill library has no skill for 2D/rig animation. It only has `animate` (React UI animation) and `roblox-vfx`. The VFX principles from roblox-vfx (impact frames, layered sparks, flipbooks drawn with numpy) carry over to fights in `scene.py`.
