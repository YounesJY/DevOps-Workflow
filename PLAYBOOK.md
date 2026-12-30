---
title: Documentation Playbook
aliases:
  - Course to docs
  - Video to notes workflow
tags:
  - meta
  - workflow
---

# Documentation Playbook

How the notes in this repo were made, written so the method can be repeated for any long video course - or a book, or a conference talk.

There are two audiences. A person who wants to run the process, and an agent that needs the rules. Section 1 is the prompt to hand the agent. Everything after it is the reasoning, the format, and the checks that keep the output consistent.

---

## 1. The bootstrap prompt

Paste this at the start of a fresh session, with the video URL and the target folder. It is deliberately explicit about what to inspect before asking anything, because most of the wasted time in a project like this comes from starting to write before the transcript is trustworthy.

````text
You are building a documentation repository from a long course video.

INPUTS
- Video: <URL or local path>
- Domain: <e.g. Docker and Kubernetes>
- Language of the audio: <e.g. Arabic>
- Target repo: <path>. It may be empty or may already contain docs.
- Author's companion repo or slides, if any: <URL or "none">

GOLDEN RULES
1. One document per session or chapter. Never batch-convert.
2. English output only. Keep the original-language transcript as source
   material under raw/, never as a published page.
3. Never invent a command, flag, number, or product name. If the audio is
   unclear, say so. Reconstructed commands must be labelled as such.
4. Any claim that is uncertain, version-dependent, or likely outdated gets a
   line starting with: > ⚠️ Verify:
5. Links may only point at files that exist. Check after every document.
6. Plain Markdown only: no wikilinks, no callout blocks, no HTML. It must
   render in Obsidian, GitHub, and MarkText.

PHASE 0 - INSPECT, DO NOT WRITE
- Probe the video metadata with yt-dlp --dump-json: duration, chapter
  markers, caption languages, description.
- Inspect the target repo: existing docs, frontmatter fields, naming, nav
  pattern. If conventions exist, follow them exactly.
- Report what you found, then continue. Ask at most one clarifying question,
  and only if the answer changes the plan.

PHASE 1 - TRANSCRIPT
If captions exist (manual or auto):
- Download them, strip the cue markup, collapse the rolling duplicate lines
  that auto-captions produce, and keep one timestamp per line.
If captions do not exist:
- Extract 16 kHz mono audio, run Whisper locally with the right language
  flag, chunked by time with per-chunk output so it can resume.
- Run it as a detached background process and poll the output files. Do not
  hold the session open waiting on it.
- Produce three artifacts: .vtt, timestamped .txt, and segments.json.
Then, before writing any document:
- Report duration, word count, and the ASR glossary: a list of technical
  terms the transcription mangles and their correct spelling.

PHASE 2 - CHAPTER MAP
Produce a table: start time, end time, title, one-line content. Use the
video's chapter markers if present. Otherwise infer boundaries from topic
shifts and confirm the map with the user before continuing.

PHASE 3 - WRITE, ONE SESSION PER TURN
For each session:
- Read its full transcript slice before writing a single line.
- Outline by question, not by timeline: what problem, what mechanism, how to
  do it, what breaks.
- Follow the document anatomy and format rules in PLAYBOOK.md section 4.
- Verify every technical claim against primary sources: the maintainer's
  repo, official docs, the actual version in use. Where sources disagree,
  state the difference instead of picking a winner silently.
- Keep the instructor's structure and emphasis. Add precision, not opinions.
- Capture one full-screen 1920x1080 frame for each visual-bearing session
  with browser automation, save it under notes/images/, and embed it with
  a timestamped caption. If a frame contradicts the prose, fix the prose.
  Follow PLAYBOOK.md section 5.6 for the capture procedure.

END EVERY TURN WITH
- What was produced.
- What was verified against a source.
- What is uncertain or flagged.
- What the next session is.
Then stop. Do not start the next document in the same turn.

QUALITY GATE BEFORE REPORTING
- Run scripts/check-docs.py and fix everything it reports.
- Confirm the new document is linked from the track hub and from its
  neighbour's Previous/Next line.
````

That is the short version. The rest of this file explains each decision, so the prompt can be edited without losing the reason it exists.

---

## 2. Why a playbook file and not a long chat prompt

A prompt pasted into chat is gone when the session ends, invisible to the next person, and impossible to diff. This repo went through eleven sessions of small corrections - a better section split, a stricter verify note, a naming rule - and every correction had to survive into the twelfth.

| Where it lives | What it is good for | What it is bad at |
| --- | --- | --- |
| Chat prompt | One-off tasks, experiments | Disappears, cannot be reviewed |
| `PLAYBOOK.md` in the repo | The full method, shareable, versioned, readable by a person | The agent has to be told to read it |
| [OpenCode skill](.opencode/skills/course-to-notes/SKILL.md) | Auto-loaded when the task matches, works in any repo | Hidden from a human reader, needs a maintainer |
| `AGENTS.md` or `CONTRIBUTING.md` | Repo-specific deviations from the method | Not a method by itself |

The combination that works: **this file is the canonical method**, a short skill points the agent at it, and the bootstrap prompt in section 1 is what you paste when starting somewhere new. If the method changes, change this file. Do not fork a second copy into each repo.

---

## 3. Repository shape

One folder per track, one document per session, one hub per track, one root index. Source material stays out of the published tree.

```text
repo/
├── README.md                  # root MOC: tracks, how it was made, Dataview
├── PLAYBOOK.md                # this file
├── docker/
│   ├── README.md              # track hub: table of sessions + status
│   ├── 01-containers-introduction.md
│   └── 02-container-architecture.md
├── kubernetes/
│   └── README.md
├── notes/
│   └── images/                # full-screen frames embedded in the session notes
├── raw/
│   └── docker/
│       ├── course.ar.txt      # full transcript, timestamped
│       ├── course.ar.vtt
│       ├── course.ar.segments.json
│       └── en/
│           └── 01-containers-introduction.md   # per-session English transcript
└── scripts/
    └── check-docs.py
```

Rules that keep it navigable as it grows:

- **Numbered filenames**, two digits, matching the hub table. Sorting in a file browser then matches reading order.
- **Titles without the number.** The filename carries order, the H1 carries meaning.
- **One hub per track, no deeper.** Sub-hubs sound tidy and become dead ends.
- **`raw/` is never linked from a published page** except as a path in prose, because raw files change without notice.
- **No orphan documents.** A new file is not done until the hub links it.

---

## 4. Getting a transcript you can trust

### 4.1 Check what already exists

```bash
yt-dlp --dump-json "$URL" | jq '{title, duration, chapters, subtitles, automatic_captions}'
```

Three outcomes, three paths:

| Situation | Path |
| --- | --- |
| Manual captions in the course language | Download, clean, done in minutes |
| Auto-captions only | Download, then treat them as draft: they mangle names and numbers exactly like ASR does |
| No captions | Transcribe locally, which is the long path |

Chapter markers in the description are worth more than they look. They remove the guesswork in section 4.4.

### 4.2 The caption path

```bash
yt-dlp --write-subs --sub-langs "ar.*,en.*" --sub-format vtt -o "%(id)s.%(ext)s" "$URL"
```

Auto-captions arrive as rolling two-line cues where every line repeats in the next cue. Collapse them before use, or every sentence appears twice and the timestamps drift.

### 4.3 The transcription path

This is what the Docker notes used: no captions at all, so the audio was transcribed locally.

```bash
ffmpeg -i input.webm -vn -ac 1 -ar 16000 -c:a pcm_s16le audio.wav

# detach it; a ten-hour course is a background job, not a conversation
nohup whisper audio.wav \
  --model medium \
  --language ar \
  --output_format all \
  --output_dir work/ \
  > work/whisper.log 2>&1 &
```

Practical notes from a two-core machine:

- **Chunk by time, not by file size.** Thirty-minute chunks with one output file each let you resume after a crash and let you read a single chapter without loading ten hours of text.
- **Run it detached and poll the directory.** `nohup` or a background job, then check which chunk files exist. Never block a session on a transcription.
- **The model is a trade-off you can measure.** `large-v3` is better on accented speech and slower; `medium` is usually enough with a good glossary pass. Try ten minutes before committing to ten hours.
- **Keep all three formats.** VTT for timestamps, plain text for reading and slicing, JSON for programmatic slicing.

### 4.4 The chapter map

If the video has no chapter markers, build the map yourself:

```bash
grep -n '^\[0[1-2]:' raw/course.ar.txt | head -40
```

Read the first lines of each candidate boundary and confirm the topic actually changes. In this repo the map was verified by reading the transcript around each timestamp, not by trusting the transcript's own headings.

The map is a table, and it is the single source of truth for slicing:

| Field | Use |
| --- | --- |
| Start | Where the slice begins |
| End | Where the next slice begins |
| Title | Becomes the document title and the hub row |
| Content | One line, so you can sanity-check the split |

### 4.5 The ASR glossary

Every long transcription has recurring errors, and they cluster around exactly the words that matter. Ours included `الكنتينرس` for containers, `كوبر نيتس` for Kubernetes, `Engine X` for nginx, and `داش اي تي` for `-it`.

Write the glossary down before writing documentation. Then:

- Translate terms by meaning, not by sound.
- Reconstruct commands from context and label them as reconstructed.
- When a number or name is genuinely uncertain, flag it instead of guessing.

---

## 5. Writing one session

### 5.1 Read first, twice

Read the whole slice once to know the argument, then again with a pen: mark where the instructor states a problem, where he demonstrates, where he corrects himself, and where he repeats something from an earlier chapter.

The second read is where the useful structure appears. A transcript reads in time order; a document should read in problem order.

### 5.2 Outline by question

Each `##` heading is a question a reader would actually ask, and the section answers it. This is why the notes are usable as a reference months later: you arrive with a question, not with a timestamp.

```markdown
## 4. Why Is That Layer Not Enough?

Two cases the instructor names, and they cover most real systems:
...
```

Avoid timeline headings. "What he says at minute 12" is not a topic. If the instructor jumps between two ideas, split them; if he returns to one, merge the sections.

### 5.3 Section anatomy

Not every section needs all of these, but the order is stable:

| Element | Rule |
| --- | --- |
| Lead | One to three sentences that answer the heading directly |
| Table | Use for comparisons, flags, states, and trade-offs. Prose for reasoning |
| Code | Tagged fence, one idea per block, command plus the output that matters |
| Caveat | `> ⚠️ Verify:` when the claim is uncertain or version-dependent |
| Separator | `---` between sections, not inside them |
| Summary | `## 📌 Summary` with one bullet per durable fact |

### 5.4 Format rules

These exist so the same document reads well in three different renderers:

- **No emojis in technical text.** The one exception is `## 📌 Summary`, which is a visual anchor.
- **No wikilinks** (`[[...]]`). They break on GitHub. Plain relative links work everywhere.
- **No callout syntax** (`> [!note]`). It is Obsidian-only and renders as a broken quote elsewhere.
- **Bold for the sentence that carries the argument**, not for decoration.
- **`---` between sections.** It gives Obsidian's outline and GitHub's rendering the same rhythm.
- **English only in the published tree.** The Arabic source stays in `raw/`.
- **No filler.** If a sentence does not add a fact, a distinction, or a consequence, delete it.

### 5.5 Verification

The instructor is a good source for the shape of an idea and a poor source for its current details. A course from January 2022 will be wrong about CLI flags, deprecations, and version numbers.

The loop:

1. Read the claim in the transcript.
2. Check it against the maintainer's repo or the official documentation.
3. If it still holds, state it plainly.
4. If it has changed, keep both versions in the body, in this shape:

   ```markdown
   **As taught:** `COPY` will not create the destination directory.

   **Current:** Docker creates a missing destination directory, along with any missing parents.
   ```

5. If it cannot be checked, write a `> ⚠️ Verify:` note naming exactly what needs confirming.

Never silently modernise. The notes are a record of the course plus a correction layer, and the correction layer has to be visible - which is why the teaching is not deleted when it is corrected. A reader needs to know what the video says, because the video is what they came from; and what is true now, because that is what they will run.

Use the pair for real divergences only. Framing that is merely my interpretation does not become an "As taught" claim; it is edited to match what he actually said.

### 5.6 Screenshots as evidence

When the video shows a diagram, a terminal, an editor, or a UI, one frame is worth more than a paragraph of reconstruction. Capture one full-screen frame per visual-bearing session; skip a session that is talk-only.

The standard is **1920x1080 PNG, no crop**:

1. Open a fresh browser page per target, emulate a `1920x1080x1` viewport, and navigate to the video at the chosen timestamp.
2. Wait for the video element to load, skip any ad, mute, and pause. Hide YouTube chrome and overlays with CSS; leave the video content alone.
3. Enter fullscreen with the `f` key, not by clicking the player button through JavaScript. Verify `document.fullscreenElement` and a player rectangle of at least 1900x1060.
4. Request `hd1080`, wait until `video.videoWidth === 1920`, pause, wait about 1.5-1.8 seconds for transient overlays to fade, and screenshot the viewport directly.
5. Close the page. Do not seek one page through several timestamps; a fresh page avoids player crashes and stale overlays.

Save files under `notes/images/` with a track-prefixed name such as `docker-04-docker-info.png`. Embed each image on its own line after the paragraph it illustrates, then add an italic caption with the timestamp:

```markdown
![Terminal output from docker info showing Ubuntu 21.10 and the Docker root directory at 01:15:01](../notes/images/docker-04-docker-info.png)

*Video frame at 01:15:01: the lower half of `docker info` - containerd, Ubuntu 21.10, and `/var/lib/docker`.*
```

Screenshots are evidence, not decoration. Describe what is actually visible, not what the transcript guessed. If a frame contradicts the prose, fix the prose and record the correction; a screenshot of `pshdpdeb` does not belong beside text claiming `ps-hadoop`. Existing repos with no images can be retrofitted in one pass without touching the unrelated code diffs.

The capture is browser work: verify the viewport and fullscreen state from the page, check the saved PNG dimensions, and inspect the frame before embedding it. Ads, bot checks, and transient toasts fail the capture; retry with a fresh page.

### 5.7 Failure modes seen in practice

| Failure | What it looks like | Fix |
| --- | --- | --- |
| Timeline dump | Sections follow the video, not the topic | Re-outline by question |
| Invented command | A flag that sounds right but does not exist | Reconstruct from context and label it |
| Flattening | Every chapter gets the same weight | Give the pivot of the chapter its own section |
| Silent correction | Modern behaviour presented as if he said it | Keep the difference visible |
| Summary as table of contents | Bullets restate headings | Bullets state facts you can act on |

---

## 6. Navigation that survives growth

### 6.1 Frontmatter

Same fields everywhere, so Obsidian's graph and Dataview, GitHub's rendering, and a plain text search all agree:

```yaml
---
title: Networking
aliases:
  - Docker networking
  - Bridge, host, none
track: docker
session: "03:03:40 - 03:47:31"
source: Docker and Kubernetes course (Arabic)
tags:
  - docker
  - networking
---
```

| Field | Purpose |
| --- | --- |
| `title` | Human title, matches the H1 |
| `aliases` | What someone might type into quick-switcher |
| `track` | Groups sessions in Dataview and graph view |
| `session` | Time range in the source video, quoted to stay a string |
| `source` | Attribution, identical across a track |
| `tags` | Topical, lowercase, one concept each |

Quote the time range. Unquoted `03:47:31 - 04:22:22` survives most parsers, but one of them will eventually read it as a sexagesimal number.

### 6.2 Prev and next

One line under the H1, built from the hub's order:

```markdown
[Docker track](README.md) · **Previous:** [Containers Deep Dive](09-containers-deep-dive.md) · **Next:** [Networking](10-networking.md)
```

The first document has no `Previous`, the last has no `Next`. A forward link to an unwritten file is a broken link, so add it when the next document exists, not before.

### 6.3 Track hub

The hub is a table and a status, nothing more:

```markdown
| # | Session | Video | Status |
| --- | --- | --- | --- |
| 10 | [Networking](10-networking.md) | 03:03:40 | Done |
| 11 | Storage | 03:47:31 | Next |
| 12 | Containerizing an Application | 04:22:22 | Planned |
```

Unwritten sessions stay unlinked. `Done` / `Next` / `Planned` is enough - no percentages, no checkboxes that rot.

### 6.4 Root index

Three things: what the repo is, a table of tracks, and how the material was made. Then a Dataview block for people who use Obsidian:

````markdown
```dataview
TABLE track AS Track, session AS Session
FROM #docker OR #compose OR #swarm OR #kubernetes
WHERE track
SORT track ASC, session ASC
```
````

This is progressive enhancement. MarkText shows the code block, GitHub ignores the query, Obsidian builds the table. Nothing essential may depend on it.

### 6.5 Related blocks

Each document ends with two or three links that answer "what should I read next, and why":

```markdown
## Related

- **[Containers Deep Dive](09-containers-deep-dive.md)** - the writable layer and why `rm` loses everything
- **[Networking](10-networking.md)** - `docker cp` and the loop this chapter fixes
```

The reason after the dash is the whole point. A bare list of links is a table of contents with extra steps.

---

## 7. Quality gates

One script, run after every document. It catches the failures that are invisible while writing and obvious to a reader.

```bash
python3 scripts/check-docs.py
```

It checks:

| Check | Why |
| --- | --- |
| Relative links resolve | The most common way a docs repo rots |
| No `[[wikilinks]]` | Breaks on GitHub |
| No `> [!callout]` | Breaks outside Obsidian |
| Frontmatter has required keys | Keeps Dataview and graph view working |
| Session docs have `## 📌 Summary` | The format contract |
| Heading numbers ascend | Catches a copy-paste section |
| One H1 per document | Two H1s split the outline |

Warnings do not fail the build; errors do. Link failures are errors.

The checker skips `![...](...)` image embeds because its link regex excludes the leading `!`. When screenshots are part of the deliverable, separately confirm that every referenced image exists under `notes/images/`, that no file is unused, and that every PNG is 1920x1080.

---

## 8. Working with an agent

### 8.1 One document per turn

The unit of work is one session. It is large enough to be worth reviewing and small enough to finish. Ending the turn with a report and a next step gives the reader a place to intervene, which is the actual value - not the speed.

Each turn ends with the same four lines: produced, verified, uncertain, next.

### 8.2 Background jobs

Anything that takes more than a couple of minutes runs detached:

- Transcription.
- Audio extraction on a long file.
- Whisper model downloads.
- Repository-wide checks on a large tree.

The pattern is always the same: start the process, write to a log, poll the artifacts, and keep working or end the turn. A session that sits waiting on `ffmpeg` is a session that cannot be interrupted cleanly.

### 8.3 Subagents

Use them for work that is parallel, bounded, and read-only. Do not use them to write the documents.

| Good use | Why |
| --- | --- |
| Verifying a batch of claims against docs | Independent, parallel, no shared state |
| Slicing a huge transcript into chapters | Mechanical, easy to check |
| Auditing links, frontmatter, headings | Deterministic output |
| Summarising a reference page before you cite it | Saves context |

| Bad use | Why |
| --- | --- |
| Writing a session document | Voice drifts between agents, and the result reads like a patchwork |
| Splitting one chapter across agents | They cannot see each other's decisions |
| Anything needing the full transcript in view | The context is the point |

A subagent starts with no memory of the session, so the prompt has to carry the constraints explicitly: format rules, no invented commands, verify notes, and the exact output path. If the instruction would not survive being read by a stranger, it is not ready to hand over.

### 8.4 Commits

Commit in batches that match a unit of meaning - a few sessions, or a correction pass. Never bundle a review pass on an old document with new material, because the history stops telling you what changed when.

Push only when asked.

---

## 9. Adapting the method

| Source | Change |
| --- | --- |
| Conference talk, 40 minutes | One document, no hub, no prev/next. Sections by argument |
| Book | One document per chapter, one hub per part. `session` becomes `chapter` |
| Paper | One document: problem, method, results, limits. Verify against the code, not the abstract |
| Livestream or unscripted series | Chapters are unreliable; build the map from topic shifts and expect tangents |
| Course with slides | Pull frames at section boundaries for claims the audio does not state, and cite the timestamp |

The parts that do not change: one unit per document, question headings, verify notes, plain Markdown, a link check.

---

## 10. Troubleshooting

**The transcript is unusable.** Re-run the worst chunks with a larger model before rewriting anything. A bad transcript produces confident, wrong documentation.

**The video has no chapters and the topics blur.** Ask the instructor's own repo or the course description for an outline. If neither exists, split at the places where he changes medium: demo to explanation, terminal to slide.

**A document grows past 400 lines.** It is usually two chapters that the timestamp map merged. Split at a natural boundary and give each part its own hub row.

**The repo already has conventions.** Follow them even where this playbook disagrees, then record the difference in the repo's `AGENTS.md`. Consistency inside a repo beats consistency with a template.

**A claim cannot be verified.** Say so in the document, in a verify note, naming the thing to check. An honest gap is more useful than a plausible sentence.
