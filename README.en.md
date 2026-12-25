![Megatext — a robot assembled from editorial tools](assets/megatext-social.jpg)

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

## Worked examples

These are actual Codex outputs in Russian, using fictional source material. The prompts are summarized in English.

### 1. Draft a notice from notes

**Request.** Write a short notice for residents. Water will be temporarily shut off for scheduled maintenance on Wednesday from 10:00 to 13:00, in the second entrance only. The source notes use bureaucratic wording.

**Megatext’s output**

> В среду с 10:00 до 13:00 воду отключат только во втором подъезде из-за планового технического обслуживания.

The result tells residents when and where the outage will happen and gives the reason in one sentence.

### 2. Edit a draft without losing its conditions

**Request.** Edit the draft lightly. Keep both bullet points and the quote verbatim.

<details>
<summary>Original draft in Russian</summary>

~~~markdown
## Вводная

По предварительной оценке мы можем принять до 12 заявок, если зал подтвердят. В контексте всего вышесказанного, собственно говоря, хочется отметить, что это решение является очень важным шагом вперёд.

- Условия — [в памятке](https://example.org/a_(b)?T=X#section).
- Координатор написал: «Пока  без гарантий».
~~~

</details>

**Megatext’s output**

~~~markdown
## Вводная

По предварительной оценке, если зал подтвердят, мы сможем принять до 12 заявок.

- Условия — [в памятке](https://example.org/a_(b)?T=X#section).
- Координатор написал: «Пока  без гарантий».
~~~

The edit removes a generic claim about progress. It preserves the preliminary estimate, the condition about the venue, the cap of 12 applications, the full URL, and both spaces inside the quote.

### 3. Check facts without web access

**Request.** Check whether 24 people took part in the pilot and whether 72% of them returned. The attached log records 24 participants on day one, which is the day the draft is about. Web access is off.

**Megatext’s output**

> - **В пилоте участвовали 24 человека. Подтверждено по предоставленному документу.** В строке 4 «Журнала пилота» указано «Участников первого дня: 24». В черновике пилот — это первый день.
> - **72% участников вернулись. Не проверено.** В строке 4 нет данных о том, сколько участников вернулись.

The log supports the participant count. It provides no evidence for the return rate.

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
