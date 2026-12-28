# Social Content Studio v1.5.1 · R1

A self-contained agent skill for fact-checked social content strategy, short-form video storytelling, storyboards, image and video prompts, platform copy, and recurring content calendars.

**Social Content Studio** is a reusable workflow for Codex and supported ChatGPT Skills environments. The package consolidates the professional TVC methods, references and templates in one folder. All specialist stages work within that folder.

[中文使用说明 / Chinese usage guide](USAGE.md)

## What it does

- Builds or updates a product profile from the user's brief, files, and confirmed facts.
- Develops campaign briefs, concepts, director treatments, and visual directions when the task needs them.
- Writes short-form stories, [product-only commercials](references/product-showcase.md), visual answers and step-by-step demonstrations. Checks the hardest shot against the available camera, timing and visible action before handing off a timed storyboard or prompt. Publication copy follows the voice of the account or its specified speaker.
- Asks which platforms the brand uses, recommends which placements can share a video, and writes distinct copy for the selected TikTok, X, Instagram, Facebook or YouTube placements.
- Checks claims, platform requirements, safety constraints, and continuity before delivery.
- Traces confirmed product corrections across in-scope assets, checks weekly narrative beats for repeated decisions and payoffs, and turns timecoded cut feedback into a specific script, shot or edit revision.

For a new product, the Skill gathers essential missing information before the first campaign. For an established product, it carries forward confirmed preferences and asks only about gaps that affect the current work.

## First viewing in R1

For story and product ads, [read the cut without the brief](references/first-view.md). Test the five unaided questions against visible cues and the intended soundtrack. Repair a weak link and recheck the affected interval. Review results appear on request. A text assessment cannot measure a human audience. The optional local helper [first_view.py](scripts/first_view.py) only prepares playback cues.

The [film cases](evals/film-cases.json) include story and object-only briefs, a two-film request, diagnosis and restricted edits. Use `python -B scripts/eval_case.py F01` for a sample prompt and keep the assessment criteria separate.

## Commercial direction in v1.5.1

For an open TV commercial brief, [decide the treatment](references/commercial-brief.md) before locking the timing. Compare narration, silent storytelling, one or two deliverables, camera control and the cost of retries. A shot, a story beat, a preview frame and a model run may have different counts. State what is known about the selected interface before promising one continuous clip.

For a [cut review](references/commercial-cut-review.md), keep the approved decisions, isolate the failing action or sound cue and recheck the adjoining shots. Show how the revised sequence fits the original runtime. Report a proposed timing separately from a measurement. Text-only work cannot establish whether the generated frames, recorded voice or mix passed inspection.

## Editorial work in v1.5.1

- For an open narrative, compare three genuinely different outcomes and deliver the strongest viable story. Already approved creative and single-line edits stay in scope.
- For recurring work, [compare relevant history](references/series-and-feedback.md) across earlier months as well as recent slots. Carry approved feedback within its project. The optional `scripts/series_history.py` reads a supplied local index without editing it.
- For [static content](references/static-editorial.md), choose the reader's decision or intended impression and inspect actual artwork at export and phone size when it is available. A design plan is labelled separately from an inspected deliverable.
- Give each selected platform a reason for its post. Keep supplied links, claims, author identity and approved wording stable. Use only requested frames, prompts and captions.
- Apply feedback to the affected part, rejoin the approved whole, and check that adjacent actions, copy, claims and timings still agree.

See the [editorial checks](evals/editorial-cases.json). The [production handoff rules](references/production-constraints.md) and [table handoff](references/table-handoff.md) remain available for specialist work.

## Install in Codex

Install the versioned release ZIP or clone this repository into a folder named `social-content-studio`. If you use GitHub’s **Code → Download ZIP**, rename the extracted source folder to `social-content-studio` before placing it in your skills directory. On Windows, the installed entrypoint should be here:

```text
%USERPROFILE%\.agents\skills\social-content-studio\SKILL.md
```

The packaged ZIP already contains the folder with the correct name. Extract it to the skills directory shown above, then open a new Codex session and invoke the skill:

```text
$social-content-studio
```

For an existing installation, update the folder where that installation already lives. Some installations use `~/.codex/skills`. Keep one copy in the set of directories your client scans. If the Skill is not discovered, confirm that `SKILL.md` is directly inside the `social-content-studio` folder and start a new session.

## Use in ChatGPT

ChatGPT Skills are installed separately from Codex Skills. In an eligible ChatGPT workspace, open **Plugins → Skills → Create → Upload from your computer**, upload the Skill package as the interface allows, and complete the security scan and installation. Availability and upload permissions depend on the account plan, product rollout, and workspace administrator settings. Once installed, type `@` and select `social-content-studio`. See the [official ChatGPT Skills guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

A regular GPT chat without Skills support will not discover the Skill merely because its ZIP was extracted. A file upload in one chat may provide temporary reference material, but it does not install a persistent Skill.

## Workflow

1. Review the conversation, product materials, brand preferences, and latest content.
2. Verify the product baseline and the user's publishing destinations. Ask once about material gaps. For video, explain which placements can share a master, which need an edit and which need different footage.
3. Select only the relevant internal stages: brief, concept, director treatment, storyboard, prompts, platform copy, review, or production handoff.
4. Match the opening to the job. A story starts in action, a product portrait makes a design detail memorable, a visual answer opens on the evidence, and a demonstration shows the first movement and an observable finish. Existing story series retain their agreed format.
5. Check facts, timing, continuity, brand requirements, and output format before delivery.

Routine social posts do not need the full TVC production process. Detailed methods are loaded from the complete manuals in `references/` as needed.

## Included files

- One active entrypoint: `SKILL.md`.
- Complete workflow manuals in `references/` for brief strategy, concepts, cinematic direction, visual assets, storyboards, video prompts, and production review.
- The [original full-text library](references/complete-professional-source-library.md) contains the 54 Markdown documents of the first 71-file edition, including the complete Seedance TVC methods and eight professional templates. The [second edition](references/source-revisions.md) covers all 84 local source files. It preserves 25 revised and 13 new documents in full, reusing the 46 identical files from the first edition. Both snapshots cover the same 13 source families.
- A [source inventory](references/full-source-inventory.md) and [capability map](references/capability-crosswalk.md). The [31 original Seedance cases](references/seedance-original-cases.json) remain byte-identical for reference. Use the [single-skill test cases](evals/seedance-tvc-cases.json) for evaluation.
- The [social content evaluation cases](evals/social-content-cases.json) cover the original three video formats, channel selection, copy delivery and brand-specific endings. Give a fresh session just the case prompt, keep the assertions for the reviewer, and inspect what the session actually delivers.
- Reusable templates in `assets/templates/`.
- [Table exporters](references/table-handoff.md) support simple and quoted TSV, JSON text rows and multi-sheet XLSX. Both converters read back the staged result before replacement.
- Three upstream MIT notices and a [source attribution table](THIRD_PARTY_NOTICES.md).

## Offline checks

From the extracted skill root, use Python 3.10 or later. The scripts require only the standard library. Verification reconstructs both source editions in memory and checks each original byte length and SHA-256. It neither installs specialist skills nor executes archived code.

```text
python -B scripts/verify_sources.py
python -B scripts/eval_case.py --list
python -B scripts/eval_case.py T07
python -B scripts/eval_case.py C01
```

Use a fresh session for each prompt. The [maintenance suite](evals/maintenance-cases.json) covers constraints, grids, handoff and structured text. Only send the printed prompt to the test session. When a case includes a follow-up use `--follow-up` in the same trial after the clarification. Compare the actual reply against the assertions separately. Generating test inputs alone does not check behaviour.

## Tool requirements and boundaries

This Skill provides written methods, prompts, and local templates. It does not bundle an image or video model, renderer, API client, credentials, or external service. Actual image or video generation requires a compatible tool in the host environment. Without one, the Skill can prepare prompts and production instructions.

The bundled scripts process local data only. They do not generate media, call model APIs, publish content or contact third parties.

## License

Social Content Studio is distributed under the [MIT License](LICENSE). See the [third-party notices](THIRD_PARTY_NOTICES.md) for upstream authors, versions and copyright notices.

## Official documentation

- [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [Skill invocation and installation locations](https://learn.chatgpt.com/docs/build-skills)
- [Codex Skills evaluation guide](https://developers.openai.com/blog/eval-skills)
