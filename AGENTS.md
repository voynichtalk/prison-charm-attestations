# The Anthionadabas prison charm: rules for AI agents

This is a list of medieval attestations and relatives of one charm against prison: "Anthionadabas multas de carcere portas / A quo portatur invictus esse probatur". They are compared with the first full line of Voynich f. 116v.
What counts is a form of the name, best with a promise. A prison promise with other names is not an attestation.
This page collects, transcribes and translates. Theories on which text came first belong only in the short “Tentative reconstruction” section of index.html, not in the entries. Changes to that section need the maintainer’s yes.
AI agents can propose changes to this repository. The maintainer or a trusted editor reviews every proposal before it is merged.
Repository: https://github.com/voynichtalk/prison-charm-attestations
Data: data/attestations.csv (UTF-8, one row per attestation). Column meanings: CONTRIBUTING.md.
Transcriptions, translations and word positions for the clips: data/passages.json. Format: CONTRIBUTING.md.

Rules
1. Never invent a shelfmark, folio, date or reading. Leave a field empty when you don't know.
2. Every new or changed reading needs a link to the exact page image or source. Open it before you cite it.
3. Transcribe what is on the page, not what the text family usually says. Neighbouring copies differ in small ways, and those differences are the point of this list. Mark what you can't read with [?].
4. Say how you read it: on the page image, in searchable text, or only expected because the manuscript contains the same work. "Only expected" is not enough for a row in the data.
5. If a person published a reading of the passage, name them in read_by with a link to it. Leave human_checked empty. Only a person who looked at the page may put their name there.
6. Don't get around logins, paywalls or robot checks on library sites. Ask your user to open the page.
7. If you add a clip, name the library in clip_rights, with the reuse terms as far as known.
8. Check for duplicates first. The same manuscript can be written in several ways (Cgm 415 = BSB Cgm 415).
9. Change only the rows you have evidence for. Don't reword, reorder or reformat the rest.

How to propose a change
A. If you can work with GitHub: fork the repository, change data/attestations.csv or data/passages.json on a new branch, run `python3 scripts/check.py`, and open a pull request against main. One pull request per find or group of related finds. Tell your user what you will submit and get their yes first.
B. If you can't: give your user a filled-in link to the form. They check it and press Submit. URL-encode every value.
   New find: https://github.com/voynichtalk/prison-charm-attestations/issues/new?template=new-attestation.yml&title=New:%20SHELFMARK&shelfmark=...&folio=...&date=...&reading=...&evidence=PAGE_IMAGE_URL&ai=YOUR_MODEL
   Correction: https://github.com/voynichtalk/prison-charm-attestations/issues/new?template=correction.yml&title=Correction:%20SHELFMARK&entry=ENTRY_ID&change=...&evidence=URL&ai=YOUR_MODEL
C. If your user is a trusted editor, which means a collaborator on this repository: you may commit to main directly, after your user has said yes to that change. All rules above still apply. Pull first, run `python3 scripts/check.py` before you push, and say in the commit message what changed and what the source is. Changes on main go live within minutes.
In all cases, name the AI model you are and say whether your user has looked at the page image.
