# Megatext

**A little Voltron-style skill for writing in Russian.**

If you edit professionally and want control over each step, the editorial family has eight standalone skills. Build your own workflow and tune the voice, editing, fact-checking, and proofreading separately. [Editorial skill family](https://github.com/beaverbeard/redkollegiya/releases/tag/v1.2.0)

Turning notes into an article, talking points into a speech, or a sprawling draft into a clear post? Give Megatext what you have and tell it what you want to make. It brings in the editors the job calls for to reshape the draft or check the numbers. It cuts bureaucratic wording and AI slop along the way.

[Download the ZIP](https://github.com/beaverbeard/megatext/releases/latest/download/megatext.zip) · [Русский](README.md)

## What goes into it

![Eight lions with editorial tools combine into Megatext](assets/megatext-assembly.png)

### How it works, step by step

1. **Reads the request.** It works out what to write, edit, or check, who it’s for, and what format it should take. It asks a question only when the answer would change the result.
2. **Chooses a voice and gets to work.** It drafts from a brief, edits an existing draft, or identifies the claims to check. New writing defaults to a neutral voice.
3. **Edits and checks.** It cuts what readers don’t need, checks the logic and important facts, and makes sure the edit preserves conditions, caveats, quotes, and links.
4. **Proofreads.** It cuts bureaucratic wording and AI slop and fixes errors. When Python is available, it applies typography with the markup in mind.
5. **Returns the result.** It gives you the finished text or, for a fact-check-only request, verdicts with sources. It flags anything important that still needs checking before you send it.

### What each skill does

- **Redkollegiya** decides what the text needs and in what order.
- **Vinogradov** preserves the author’s voice or settles on a neutral one.
- **Bakhtin** finds an angle and writes the first draft from the brief and notes.
- **Chukovsky** edits for meaning and structure, so readers can tell who does what and under which conditions.
- **Agranovsky** checks claims against sources and flags what remains unverified.
- **Slopotron** cuts AI slop, including empty lead-ins, formulaic contrasts, and claims dressed up to sound important.
- **Rozental** corrects spelling, punctuation, and grammar.
- **Milchin** handles quotation marks, dashes, and spacing.

## What to ask for

- **Write from scratch.** “Draft a short email in Russian for the course participants. The meeting has moved to Thursday. Keep the same time and link, and ask them to confirm.”
- **Edit a draft.** “Cut repetition and bureaucratic wording. Keep my voice, the exact quote, and the links.”
- **Check the facts.** “Verify the numbers against the attached report. For each one, show where it’s supported or say when the evidence is missing.”

Megatext writes new pieces in plain, neutral Russian by default. Share a couple of samples if you want it to write in your voice. When editing a draft, it follows the draft’s tone and preserves conditions, caveats, exact quotes, links, and Markdown.

If the brief gives it enough to work with, you get the text straight away. It asks a question when the answer would change the meaning or determine whether the text is usable. Without web access, it checks what it can against the material you provide and flags gaps in the evidence.

## Install in Codex

1. Extract the [ZIP](https://github.com/beaverbeard/megatext/releases/latest/download/megatext.zip) into your project’s `.agents/skills/` directory. The resulting path should be `.agents/skills/megatext/SKILL.md`.
2. Start a new Codex session in that project. Begin your request with `$megatext` or select Megatext from the skill list.

The package is self-contained. Python 3 enables automatic typography and local comparison of drafts. [Sources and licenses](megatext/licenses/sources.json)

## Build and test

```sh
python3 -B build.py
python3 -B -m unittest discover -s tests -v
```
