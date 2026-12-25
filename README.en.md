# Megatext

**A little Voltron-style skill for writing in Russian.**

Bring Megatext whatever you’re working on. It can turn notes into an article, talking points into a speech, or a rough draft into a piece that holds together. You can also ask it to check the facts or give the text a final proofread. Describe the job as you would to an editor.

Megatext writes in plain Russian with a neutral style by default and cuts bureaucratic wording. If you want it to sound like you, include a few samples. When editing a draft, it preserves the style you’ve already established.

[Download the ZIP](https://github.com/beaverbeard/megatext/releases/latest/download/megatext.zip) · [Русский](README.md)

## How Megatext works

![Eight lions with editorial tools combine into Megatext](assets/megatext-assembly.png)

1. **Gets the brief.** It works out who will read the piece, where it will appear, and what the reader should take away. It asks a question only if the answer changes the result.
2. **Works with what you give it.** From notes, it builds a line of thought and writes the piece. In a draft, it looks for gaps between paragraphs, missing examples, or conditions the reader needs to know. For fact-checking alone, it pulls out the claims to verify.
3. **Checks the facts.** It checks disputed figures, dates, and quotes against available sources and flags specific claims it still can’t verify. As it edits, it preserves conditions, caveats, exact quotes, links, and Markdown.
4. **Proofreads.** It cuts AI slop and bureaucratic language. It gets empty introductions to the point and checks whether big conclusions have any support. It fixes errors and, when Python is available, tidies up quotation marks, dashes, and spacing.
5. **Hands back the result.** Usually that’s the finished piece. A fact-check comes back with verdicts and sources. Anything that calls for the author’s judgment is flagged separately.

## What to ask for

- “Turn these talking points into a five-minute talk in Russian for people new to the project. Open with the problem we were trying to solve.”
- “Here’s a draft article. Bring the main point forward and cut repetition and bureaucratic language. Keep my style, the exact quote, and the links.”
- “Check the numbers in this paragraph against the attached report. Give me the page for each figure. Flag anything the report doesn’t support.”

## Install in Codex

1. Extract the [ZIP](https://github.com/beaverbeard/megatext/releases/latest/download/megatext.zip) into your project’s `.agents/skills/` directory. The resulting path should be `.agents/skills/megatext/SKILL.md`.
2. Start a new Codex session in that project. Begin your request with `$megatext` or select Megatext from the skill list.

The package is self-contained. Python 3 enables automatic typography and local comparison of drafts. [Sources and licenses](megatext/licenses/sources.json)

## Build and test

~~~sh
python3 -B build.py
python3 -B -m unittest discover -s tests -v
~~~

## For professional writers and editors

We make a family of eight editorial skills for Russian. If you write a regular column, you can build a style profile from published work and include it with each brief. If an article has already been edited, you can run a standalone fact-check, then proofread and typeset once the edits are approved.

- **Find the angle and draft.** One skill builds a style profile from your samples. Another uses that profile, the brief, and your material to choose an angle and write a draft. [Author style](https://github.com/beaverbeard/vinogradov) · [Drafting](https://github.com/beaverbeard/bakhtin)
- **Edit and verify.** Developmental editing checks structure and logic. The fact-checker breaks the text into claims and shows the evidence for each. A separate pass spots formulaic writing and checks for changes in meaning after edits. [Editing](https://github.com/beaverbeard/chukovsky) · [Fact-checking](https://github.com/beaverbeard/agranovsky) · [AI slop check](https://github.com/beaverbeard/slopotron)
- **Prepare for publication.** The proofreader fixes language errors. The typography skill tidies up quotation marks, dashes, and spacing. [Proofreading](https://github.com/beaverbeard/rozental) · [Typography](https://github.com/beaverbeard/milchin)

You can install individual skills or run them together through Redkollegiya. It selects the passes each job needs and flags decisions that call for an editor’s judgment. [Redkollegiya and installation guide](https://github.com/beaverbeard/redkollegiya)

### The riidaktor newsletter

In *рИИдактор*, we write in Russian about working with AI in an editorial team. We cover how to give an agent a clear brief, help it pick up a writer’s style, and catch a fact it made up. Try the techniques on a draft you’re already working on. [Subscribe to the newsletter →](https://redaktozavr.ru/rAIdactor?utm_source=skills)
