# First-view review for an advertisement

Use a compact check before delivering a new ad, a material rewrite or an ad prompt. For a local edit, check the altered beat and its two joins only. Use the viewer's question and the verified outcome for a demonstration or an answer. Do not turn a caption, platform selection or the client's settled production decision into a new film. Keep the review private unless a review, score, test record or unresolved limitation is requested or needed.

## Watch once on paper

Set aside the brief. Read the cut in order at the intended size and pace, with the actual crop, graphic placement and playback conditions. Use only what the audience would receive. A shot label, an actor's motive, a named product in a prompt, an explanation of the symbolism and a note about an intended edit are invisible. Replace interpretive language with observations. “A thumb leaves the switch and a circle goes dark” is visible. “The owner feels reassured the battery is safe” needs independent evidence.

Run the screen-only reading with genuine on-screen words intact. If sound is part of the idea, also consider the intended track and note exactly what changes. Do not silently give the muted version a transcript. Do not strip approved subtitles or penalise a deliberate sound-led concept for using sound. For a silent film there is one reading. For an ad promised to work on mute, protect the decisive information in the image or permitted type. In a two-treatment request, read each film separately.

## Ask without giving away the answer

Get a short, ordinary-language answer to each question before comparing it with the brief.

1. What happened, or what did you notice about the object?
2. What, if anything, do you think was being advertised?
3. What changed for someone, or which design detail could you now recognise?
4. What precise action, sight, word or sound made you think that?
5. What single image, phrase or sound stayed with you?

For brand recall, ask for the name only after the unaided answers. Record “unknown” where appropriate. Separate recognition of a category from recognition of the brand and proof of an advantage. An unlabelled, closed case may convey a distinctive inlay without revealing its contents. A film can deliver that design memory without proving a function. A request for a category that the permitted view cannot identify needs a supported cue or a clear limitation. Never manufacture missing evidence.

## Check what appears to be for sale

Name the strongest competing product or event. In particular, a story can prove the benefit but still sell the contents instead of the container, the service instead of the device, or the occasion instead of the tool. Ask which object gets the opening emphasis, decisive change and last satisfying image. In a sales scene the character’s purchase and the advertised item can be different. Do not count a brand name or product noun that appears only in directions.

If a rival dominates, give the actual item an unmistakable visual signature in the action. Show it doing more than holding a message. For example, let a real frame stay constant while its contents change, and let the final composition repeat that relationship. Keep other props visually subordinate. Delay any explanation that gives away the information the product is meant to reveal. Cover the faces and mentally remove the readable message. If an occasion carries the entire memory, give the specific product action the reveal and keep its result clear through the human response. Recheck the image without the joke. Where wording is allowed and genuine ambiguity remains, integrate the supplied name and plain product category on an approved surface or as a short, tracked editorial caption over the relevant view. Prefer a readable in-scene cue to adding a new ending. Keep generator letters and unapproved markings off hardware. For no-text portraits, carry identity through shape and the available views. Never break a client's exclusions to force category recall.

## Repair and replay

Compare the strongest plausible alternative reading with the intended one. Find the earliest instant at which the two diverge. If the person's choice would work just as well without the item, put the observable product consequence before the rival cause. If a reflection is more memorable than the object, connect it to the specific visible surface or simplify it. If a text reveal carries the story, test the actual reading window after occlusions, motion and crop. Keep the best part of the existing idea.

Revise the smallest unlocked element, move its effect into the timed prompt and repeat the affected reading. Recheck the other audio condition, handoff, total runtime, brief exclusions and any approved master. Keep the better version. Revert a change that weakens the point or adds a physical contradiction. Stop when the intended takeaway is supported under the required conditions, the remaining limit needs an asset or decision, or another pass adds no useful improvement. Respect “review only” and preserve everything outside an approved repair.

For a short story, reread the busiest cue at speed. If its main action, relevant text and an emotional response require three separate looks, remove the least important errand and give the decisive cue its own reading time. A reviewer who knows the intended ending can overestimate the time available.

When asked for a score, assess the opening, economy, completeness, comprehension, product relevance, shot design and one distinctive memory. Use the design relationship and its final visible form for an object portrait. Give a concrete cue or reservation for each judgement. Separate missing verification from a creative defect. Never claim a score as a measurement of sales, retention or human comprehension.

## Independent checks when requested

A self-check can spot gaps but the author knows the brief. For an explicitly requested independent evaluation when permitted and available, use a fresh reviewer with only literal playback cues, no brief, filenames, desired answers, prior grades or draft history. Give sound and silent conditions to different readers if possible. Ask the same five questions without disclosing the product. Compare the independent report to the brief only afterwards. Keep the input and result distinct. Use the actual outcome to adjust the ad and retest. No outside contact, publication or upload is part of this method.

For a text-only review, clearly describe the source as a script. A second reading by the author is an internal check. A separate model reading is a simulated first impression. Report human viewing, full playback, audio verification or measured response only if actually performed. If a separate reviewer is unavailable, state that limit when a user requested independent testing, and give a useful internal review.

### Optional local cue sheet

Ordinary ad writing needs no script, new files or additional software. To hand off a longer text trial locally, [first_view.py](../scripts/first_view.py) accepts a UTF-8 JSON array of consecutive numeric seconds and literal strings. Use only observable cues. Screen text includes the words actually visible, including approved subtitles. Keep speech only in audio unless really subtitled.

~~~json
[
  {"start":0, "end":1.5, "picture":"A closed navy cover lies flat.", "audio":"A page rustles."},
  {"start":1.5, "end":3, "picture":"A white card slides from the edge.", "text":"SATURDAY"}
]
~~~

From the extracted skill folder run `python -B scripts/first_view.py cues.json --mute` for the screen reading and omit `--mute` for the intended track. The helper prints only the time and cue fields. It rejects unknown fields, duplicate keys and inconsistent timings. It neither inspects a film nor interprets descriptions. Check the literal wording yourself before handing the anonymous output to a reviewer. It cannot remove an answer embedded in a sentence.
