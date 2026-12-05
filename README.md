# RISE Symposium subtitle correction and translation

This repository holds source presentation subtitles and corrected translations. Use the original-language transcript as the reference for meaning; repair clear transcription errors before translating. Preserve the speaker's voice, arguments, self-identification, and intended meaning. A subtitle edit is not a historical fact-check.

## Required first step for every task

Read the current version of this README, including the glossary and unresolved terms, before every translation, correction, or review. Also read AGENTS.md, the requested source and target files, and any relevant existing correction script or review notes. Do not rely on an earlier chat, a cached glossary, or filenames alone to identify the spoken language.

This document is the project's shared terminology record. Update it when a task establishes a useful term, name, translation decision, or unresolved ambiguity. Read the updated version again when starting the next task. A README cannot force an unrelated future chat to load it: use a prompt from PROMPTS.md to make that requirement explicit.

## Repository layout

- Root SRT files: original inputs. Do not overwrite, rename, or delete them without explicit approval.
- corrected/<speaker>-en.srt and corrected/<speaker>-fr.srt: corrected deliverables. Use -es or another appropriate language code when required; do not assume every pair is English/French.
- scripts/: reproducible correction or validation scripts.
- .github/workflows/: automation. Inspect relevant workflows before changing files that may trigger them.
- README.md: workflow, glossary, and unresolved terminology.
- AGENTS.md: short instructions for assistants working in the repository.
- PROMPTS.md: copy-ready requests for future tasks.

Keep existing filename spelling and case for source references. Ignore files beginning with ._ when pairing transcripts; do not delete them as part of a translation task. Do not create empty subtitle files, abbreviated transcripts, or scripts in place of the requested SRT deliverables.

## Workflow

1. Read the current project instructions and glossary. Inspect repository contents, the destination branch, existing outputs, and automation. Identify the presentation, speaker, original language, reference transcript, and translation direction from content and available context. Resolve only consequential ambiguities with the user.
2. Read both transcripts in full. If a tool truncates a response, obtain and inspect the remainder or verify a complete local copy against the repository file. Never treat a partial tool response as a complete transcript.
3. Correct the original-language transcript first. Fix clear speech-recognition errors, punctuation, names, and accidental repetition. Do not turn conversational speech into an essay or remove meaningful qualifications, humour, or audience exchanges. Do not rewrite an unusual historical claim merely because it seems doubtful.
4. Translate or revise the target against the corrected source, working across whole sentences and nearby cues. Use natural Canadian French for French outputs and Canadian English for English outputs unless instructed otherwise. Avoid literal translations of place names, institutions, idioms, or specialist terminology. Preserve meaningful changes between 'I', 'we', and 'they'. Determine grammatical gender from the relevant speaker or quoted person, not a blanket rule for the entire recording.
5. Consult the glossary while editing. Verify consequential names and specialist terms against appropriate sources when necessary. Prefer the speaker's own materials, the symposium programme, community or institutional sources, and specialist references. Public spelling evidence does not establish exactly what was spoken.
6. Handle uncertainty conservatively. Do not invent a proper name, nation, reserve, statistic, legal title, or missing phrase. Keep recoverable wording and use a short uncertainty marker only where needed. State whether uncertainty comes from the supplied transcript or audio review. Without a recording, do not claim that a passage was inaudible. Do not describe a text-only edit as audio-verified.
7. Preserve each file's original cue numbers and timestamps by default, even when the two languages have different cue counts. Do not force a one-to-one cue alignment. Revise within the existing cues where possible; check sentence continuity and meaning across boundaries. Any redistribution of text still needs playback review for precise synchronization. Retiming, merging, or splitting cues requires explicit permission.
8. Update the glossary with new decisions and unresolved terms, including evidence and the presentation/timecode where useful. Keep verified spellings, project conventions, and provisional readings separate. Do not promote a guess into a rule because it appeared in an earlier corrected file.
9. Validate the complete outputs. Check sequential cue numbers, expected cue counts, SRT timestamp syntax, positive durations, nonempty text, and exact timestamp preservation when retiming was not authorized. Flag pre-existing overlaps, new overlaps, excessive reading speed, and awkward line breaks. Aim for two display lines and roughly 42 characters per line where feasible; these are project review targets, not certification to a broadcaster's specification. Never drop content merely to pass a formatting check.
10. Review the diff against the originals and prior corrected versions. Ensure nothing is missing, duplicated, reordered, silently fact-checked, or left as machine-translation nonsense. Report unresolved uncertainty markers and whether audio was checked. Mark work as an editorial draft until the required review is complete.
11. Prepare the corrected SRT files and relevant documentation changes. Obtain any confirmation required by the connector before committing the exact approved content. Prefer direct file commits; use generation workflows only when appropriate and explicitly approved. Do not add automation or broaden token permissions silently.
12. Verify the actual repository results after committing. If a workflow generates the files, verify the generated SRT files, not just the workflow commit. Report the output paths and verified commit. Never say 'uploaded', 'committed', or 'finished' when the action is only proposed, queued, or unverified.

## Existing Tonya automation

The repository contains scripts/correct_tonya.py and .github/workflows/correct-tonya.yml. The workflow runs on changes to those two paths on main, or by manual dispatch, and generates corrected/tonya-en.srt and corrected/tonya-fr.srt before committing them. The script checks the original input hashes and expects 902 English cues and 999 French cues. These counts apply to Tonya only.

Do not run this script on another presentation or treat its hard-coded substitutions as a general translation system. It can overwrite Tonya's corrected outputs when rerun. Keep future approved Tonya edits consistent with the generator, or propose an explicit change to the generation policy. Updating this README alone does not update the script's embedded corrections or automatically apply glossary changes to any subtitles. Tonya's existing outputs are editorial drafts, not an audio-certified gold standard.

## Living glossary and decisions

Status meanings:
- Verified spelling: supported by the named reference; not proof of the spoken wording or an associated historical claim.
- Project convention: preferred translation or editorial treatment for this project, subject to context.
- Provisional: plausible contextual reading; do not apply globally without review.
- Needs audio/context: not resolved; keep out of automatic replacements.

The initial entries below carry forward decisions and sources from the Tonya review. Their scope and uncertainty are intentional.

| English / source form | French / preferred treatment | Meaning and usage | Status / evidence |
| --- | --- | --- | --- |
| Tonya Paris | Tonya Paris | Presenter's name; not 'Tanya Pierce'. | Verified spelling: S1, S2. |
| SamQwan / Sam'Gwan | Preserve the verified chosen spelling in context. | Public artist-name variants exist; the stage-name passage in the transcript is not thereby resolved. | Verified public name, needs audio for the spoken introduction: S2. |
| Eddy Firmin | Eddy Firmin | Symposium participant; do not substitute Eddie without evidence. | Verified spelling: S1. |
| Wendi Lee Wilson | Wendi Lee Wilson | Symposium participant; Wendi is the documented first-name spelling. | Verified spelling: S1. |
| NSCAD | NSCAD | Preserve the institutional acronym; not NASCAR. | Verified institution/context: S1, S2. |
| Institute for the Study of Canadian Slavery | Retain the official English name unless an official French name is verified. | Institution named in NSCAD's account of Tonya's residency; do not invent an official French title. | Verified official English name: S2. |
| Foundry Hill | Foundry Hill | Truro community also called 'the Hill'; not 'Founders Hill'. | Verified spelling and local context: S3. |
| Wabasca; Bigstone Cree Nation | Wabasca; retain Bigstone Cree Nation for the official organization; descriptive 'Cris de Bigstone' where appropriate. | Place and nation names, not an adjective meaning 'very big Stone'. A place-name check does not verify a speaker's genealogy. | Verified English names: S4; descriptive French is a project convention. |
| Mi'kmaq / Mi'kmaw / Mi'kma'ki | Preserve appropriate community spellings and distinguish the terms. | Do not treat people, language/adjectival forms, and territory as interchangeable. Check the context and authoritative community usage before changing a form. | Context-sensitive project convention; unresolved cases need a community source or audio. |
| unceded territory | territoire non cédé | Territorial acknowledgement; not 'unseated' or 'territoire déposé'. | Project convention; English acknowledgement context: S1. |
| Black Loyalists | loyalistes noirs | Historical group name; not 'Black lawless'. | Project convention, historical terminology; preserve the speaker's claim. |
| Jamaican Maroons | Marrons jamaïcains | Historical group name; not literal colour terminology. | Project convention, historical terminology. |
| African Nova Scotian / Black Nova Scotian | Néo-Écossais noir / Néo-Écossaise noire, or a context-appropriate descriptive expression | Preserve the speaker's particular self-identification; these are not automatic replacements for every use of African, Black, or Scotian. | Project convention; match grammatical gender and context. |
| Indigenous | autochtone | Default French choice in these presentations; not a claim that every person or community uses identical identity terms. | Project convention. |
| kinship | parenté; liens de parenté | Family and relational connections; do not automatically replace with fraternité. | Project convention. |
| land dispossession | dépossession des terres; dépossession foncière | Loss or taking of land; not 'dispositions des terres'. | Project convention. |
| deed / land title | acte de propriété / titre de propriété | Select by legal context; not every occurrence of 'act' refers to a deed. | Project convention, context-sensitive. |
| Indian Act | Loi sur les Indiens | Legal title; distinguish from ordinary uses of 'act'. | Project terminology convention; verify the statute and jurisdiction when making legal claims. |
| Negro Act | Retain 'Negro Act' pending identification. | Speaker's wording; no particular statute or jurisdiction was established in the Tonya edit. Do not imply this is another name for the Indian Act or a verified Canadian law. | Needs context/legal-source verification. |
| Black Indian | Preserve the self-identification, e.g. Indienne noire when used by Tonya. | Speaker's self-description, not a universal label or independent determination of citizenship or status. | Context-specific project convention. |
| 'Indian' / 'Negro' in historical classifications | Preserve quoted original labels where their exact wording matters; explain separately if needed. | Historical or quoted language, not the editor's preferred labels. Do not erase the point about imposed classifications through silent modernization. | Project convention. |
| one R / two Rs in Paris / Parris | un R / deux R | Surname spelling discussion; not hours, air, or art. Do not normalize distinct family spellings without evidence. | Contextual decision from Tonya, about 18:19 and 37:38. |
| Taurus | Taureau | Probable reading of 'tourist' in the personality/astrological remarks. | Provisional: Tonya, about 21:31 and 29:10; needs audio. |
| tinctures | teintures; teintures médicinales | Probable reading of 'tensions' in the medicinal-preparation passage. | Provisional: Tonya, about 39:49 onward; needs audio. |
| infungibility / infungible practice | Record the presenter's established French term before choosing a preferred equivalent. | Central symposium terminology; do not silently substitute non-fungible-token terminology or collapse theoretical distinctions. | Needs presentation-specific definition and bilingual source. |

### Evidence used for initial entries

S1: NSCAD symposium programme and acknowledgement: https://nscad.ca/rise-symposium-ii/

S2: NSCAD artist profile, including public artist name and residency institution: https://nscad.ca/this-artist-wants-to-open-the-first-black-owned-art-gallery-in-the-hrm/

S3: Colchester Historeum, African Nova Scotian History in Truro and Colchester, including Foundry Hill: https://colchesterhistoreum.ca/cmsb/uploads/african-nova-scotian-history-part-i-and-part-ii-combined-9-august-2023.pdf

S4: Bigstone Cree Nation, official website: https://www.bigstone.ca/

These references support specific spelling/context decisions, not all historical, legal, or genealogical assertions made in a presentation. If a reference is unavailable, state that rather than claiming a new verification.

### Add a glossary entry

Use this structure, extending the table or adding a longer note when necessary:

- Source term and observed variants:
- Preferred English and French forms:
- Definition in this presentation:
- Status: verified spelling / project convention / provisional / needs audio-context.
- Evidence: source URL or repository path, and speaker/timecode when relevant.
- Scope and exceptions:
- Date and reason for the decision:

Do not store unnecessary personal or genealogical information. Record only what is needed to interpret and translate the presentation. Keep conflicting evidence visible; do not overwrite a decision without explaining the change.

## Unresolved items carried from Tonya

The spoken artist-name introduction; the opening greeting and pronunciation commentary; unidentified nation/reserve/lake names; the Matthew/Mathieu de Costa name variants and burial-place wording; programme and residential-school names; several family names; the museum-display title; and medicinal-practice names need audio or additional context. The Taurus, Tracadie, Eskasoni/Shubie, Westphal, and tinctures readings should not become blanket substitutions. Public place-name evidence and phonetic plausibility are not the same as an audio check.

Preserve the distinction between editorial repair and factual review for claims about ancestry, Indigenous citizenship, reserve counts, settlement chronology, Membertou, da Costa, land rights, and laws. If factual review is requested, document it separately rather than silently changing the subtitles.

## Completion message

State which source and target were processed, the corrected file links and verified commit, whether timings were preserved, whether audio was checked, and any unresolved issues. If a write is awaiting approval or an action has not completed, report that status plainly. Avoid claiming all future sessions will remember this policy without reading the repository.
