# Video Generation Prompt Method

For TVC multi-phase product films, multi-grid-to-video conversion, or continuous long takes, also use `advanced-storyboard-and-film-structures.md`.

Translate an approved storyboard into a direct, model-readable prompt. Adapt terminology and reference syntax to the target generator. If the platform is unknown, write a clear, model-neutral prompt.

## Core structure

Build the prompt from the elements required by the shot:
- Duration and aspect ratio.
- Reference assets and what each one controls.
- Scene setup and starting frame.
- Time-segmented action in physical order.
- Framing and camera movement.
- Subject and product movement.
- Lighting and color palette, described separately.
- Dialogue, voice-over, music, sound effects, or silence.
- Ending frame, continuity locks, and negative constraints.

For progressive action, divide the full duration into clear time ranges. State the action and end state in each segment, and how that state leads into the next. Do not overload a segment with unrelated actions or contradictory camera moves.

For a 15-second story, carry the storyboard's hook, choice, product action and visible consequence into the timed prompt. In a shot with several developments, name the physical trigger and the order of the reactions. At a cut, specify the hand, object position or sound that carries the action through. Preserve enough time for the decisive movement and for the viewer to see its result. Carry the approved ending and its timing forward.

For a viewer question, put the answer or decisive evidence in the opening. In a comparison, associate each verified cue with its own state, label and sound in the timed instructions. For an operating demonstration, specify the starting state, ordered hand or product actions and the verified completion signal or end state. If the source gives a hold-time range, retain the range in the viewer instructions and allocate a real-time hold within it before showing the result.

For a fixed-duration hold, check the actual press and release timecodes against the specified duration. If release depends on a cue alone, keep contact visible until the cue occurs. Use measured take timings when available. A provisional shot window or a countdown introduced by the editor is never evidence of product response time. If the take exceeds the allotted time, extend the real-time tutorial or offer a clearly labelled excerpt.

## Reference assets and continuity

Use generic labels such as attached product reference image, character reference, wardrobe reference, or scene reference. If the model supports native tags, preserve them exactly and explain what each tag controls. For every reference, state its identity and visible design, what it controls, allowed state changes, and what must remain fixed. Never include local filesystem paths or filenames in a prompt intended for a third-party model.

Lock identity, product geometry, packaging, logo placement, wardrobe, props, location, lighting, palette, and camera behavior wherever continuity matters. Describe physical actions rather than abstract emotions. Do not invent readable text, product UI, logo details, product behavior, or packaging. Composite exact brand artwork in post when generation may distort it.

Match the physical detail to the evidence. Knowing that a lamp clips to an edge establishes attachment, but leaves the handle, latch, force and release sequence to an actual reference or demonstration. With only that fact, direct support, attachment and withdrawal of the hands at that level. A provisional design or a generic instruction to follow references does not support a specific invented mechanism elsewhere in the prompt. Request the missing detail only when the required close-up or follow-along depends on it.

For supplied motion masters and authentic recordings, separate the copyable generation prompt from the editor's handoff. Generate the story interval the edit needs. If the tool only outputs a fixed-length clip, give it a neutral handle and mark that interval for replacement. In the handoff, state the asset, final in/out and finished runtime. A supplied product recording can be synced to a visible cue there. If an exact asset is missing, identify it without claiming access or recreating it as authentic.

## Sound and camera

Specify sound only where it contributes: dialogue, voice-over, ambience, music, effects, or deliberate silence. If the user asks for production sound only, say so and exclude music or added ambience. Keep camera movement physically possible and motivated. Separate camera movement from subject or product movement.

## Complex continuous shots

For a demanding one-take, establish reusable assets first; define the world, sound, visual tone, color, framing and composition; then write the ordered physical action chain, ending event, and negative constraints. Include hand/object interaction, trigger, state change, consequence, and how the final action affects the frame. Use this expanded structure only when it improves continuity or action clarity.

## Negative constraints and regeneration

Block only plausible failure modes for the shot, such as identity drift, extra fingers, warped hands, product deformation, wrong logo or packaging, random text or subtitles, watermarks, flicker, frame jumps, camera jitter, inconsistent lighting, or unrelated props.

For a revision, separate what must be preserved, what must change, acceptable variation, and what must never change. Keep approved material fixed while correcting the observed failure.

## Prompt template

Duration and aspect ratio:
Reference map:
Scene and starting frame:
Time segments:
Camera:
Subject and product movement:
Lighting and color:
Dialogue, voice-over, music, and sound:
Ending frame:
Continuity locks:
Negative constraints:
