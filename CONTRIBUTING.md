# How to contribute

## AI agents

AI agents can propose changes too. The rules are in [llms.txt](llms.txt). An agent that can use GitHub opens a pull request from a fork. Any other can give its user a filled-in form to submit. Every proposal is reviewed before it goes in.

## By hand

Use **Suggest a correction** or the form for new finds on the page. You need a free GitHub account. If you don't have one, post in the [Voynich Ninja thread](https://www.voynich.ninja/thread-6437.html).

## What every proposal needs

1. A link to the exact page image or source.
2. The wording as written there. Use … for words left out, round brackets for expanded abbreviations and [?] for what can't be read.
3. An honest answer to one question: has a person compared it with the page?

AI invents shelfmarks and "reads" what it expects to see, so say when you used it.

## Editing the data directly

All entries are in `data/attestations.csv`. Open a pull request against `main`. Change as few rows as you can and don't reorder them. Run `python3 scripts/check.py` first. Trusted editors (collaborators) may commit to `main` directly, under the same rules.

| Column | Meaning |
| --- | --- |
| `id` | Short permanent name. Don't change it |
| `group` | `The couplet`, `Prose charms`, `Joshua’s name` or `Other uses of the name` |
| `type` | `source text`, `manuscript` or `print` |
| `text`, `shelfmark`, `folio` | What it is and where the passage stands |
| `language` | `German` (including Low German), `Dutch`, `Latin`, `French` and so on |
| `date`, `dialect` | As given by the library or the Handschriftencensus. Empty if unknown |
| `year_sort` | One year, only for sorting. An estimate if the date is a range |
| `reading` | The wording as on the page, or a short description where there is no quotation |
| `name_form` | The magic name as written on the page |
| `features` | One or more of `couplet line 1`, `couplet line 2`, `prison`, `unbeaten`, `Joshua`, `court`, `crosses`, `healing`, `name only`, separated by `; ` |
| `use` | `carried`, `ring`, `swallowed` or `not stated` |
| `status` | `page` = read on an image, by a person or an AI; `text` = read in an edition or searchable text; `forum` = reported on the forum |
| `read_by` | Whose published readings the transcription is based on, each as `name\|scope\|link text\|link`, separated by `; `. Scope is `all`, `name` (only the magic name) or `parts`. Link to the post, article or catalogue. Leave empty if there is none |
| `human_checked` | Name of the person who compared the reading with the page. Never filled in by an AI |
| `url` | Link to the page or manuscript |
| `clip`, `clip_rights` | The image of the passage, and the library with its terms as far as known |
| `found_by`, `notes` | How the entry was found (a name, a thread or a type of search), and remarks. If AI found, transcribed or checked it, name the model |

## Transcriptions, translations and marked words

An entry can have a passage in `data/passages.json`, stored under its `id`: transcription, translation and key words. If the entry has a clip, the page shows the relevant lines of it uncut, with the key words and crosses marked. If there is no clip, leave out `clip_size`, `words` and `show`; the page then shows the key words as text. Use the label `Excerpt` if only a part of the passage could be read.

| Field | Meaning |
| --- | --- |
| `clip_size` | Width and height of the clip in pixels |
| `words` | Where each key word stands in the clip: `[left, top, width, height]` in pixels, one box for each marked word. `cross` holds one box for each cross, in the order of the text |
| `show` | The pieces of the clip shown first: each has a `box` (`[left, top, width, height]`) and the `lines` in it, counted from 0 over all parts |
| `parts` | One part for each piece of the clip, each with a `label` (such as the folio, or empty), `lines` and a `translation` |

- **Lines:** everything visible in the clip, letter by letter, one item per line of the manuscript. Expand abbreviations in round brackets and put [?] after a doubtful letter. Long s is written as s. A small e above a vowel is written ä, ö or ü, a small o above u as ů.
- **Lines cut through** at the edge of a clip are left out.
- **Key words:** mark only words that match the Voynich line: `{name:…}` for the name, `{multos:…}`, `{carcere:…}` for *te car cere* (*de carcere*, *carcer*, *carcar*) and `{portas:…}`. If a word occurs twice, mark the one in the couplet or in the promise.
- **Crosses:** copy every cross on the page as `+`, give each one a box under `cross`, and add `crosses` to `features` if they stand in the charm itself. Write `[+]` for a cross that is known to be on the page but lies outside the picture; it gets no box.
- **The second line of the couplet** has no match in the Voynich line. Record it in `features`, not as a key word.
- **A word over two lines:** mark both pieces and give each its own box. Start the second piece with `+`: `{name:Antio}` and `{name:+nadabas}`.
- **Missing words:** leave the category out. Never fill it from another copy.
- **Translation:** English, close to the wording, for everything in the lines.
- If you cut a clip again, change `clip_size` and the boxes too. Look at every marked word on the page before you propose it.

## Other data files

- `data/anchor.json`: the Voynich line, in the same format as a passage.
- `data/related.json`: related texts that are not counted as entries.

## Licence

By contributing you agree that your data, transcriptions and translations are shared under [CC BY 4.0](LICENSE), credited as "Voynich Ninja thread 6437 and contributors". Library images keep their own terms.
