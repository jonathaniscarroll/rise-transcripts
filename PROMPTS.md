# Reusable prompts

## Translate or correct one presentation

Work in https://github.com/jonathaniscarroll/rise-transcripts on branch main.

Before editing, fetch and read the current README.md and AGENTS.md in full. Consult the README glossary and unresolved-term notes throughout the task; do not rely on an earlier chat. Inspect relevant automation before proposing changes.

Process this presentation:
- Speaker: [NAME]
- Original-language SRT: [EXACT REPOSITORY PATH]
- Existing translated SRT, if any: [EXACT REPOSITORY PATH OR NONE]
- Original language: [LANGUAGE, OR DETERMINE FROM CONTENT]
- Target language: [LANGUAGE]
- Audio/video reference: [LINK OR NONE]

Correct the original-language transcript first and use it as the reference for meaning. Then correct or create the translation. Preserve the speaker's voice, self-identification, and historical claims. Make routine editorial decisions yourself. Ask only about ambiguities that would materially change the meaning or requested scope. Do not invent names or missing words; use the repository's uncertainty conventions and record unresolved issues.

Preserve original cue numbers and timestamps independently in each existing SRT. Do not retime, merge, or split cues without permission. Leave all source files untouched. Save complete outputs under corrected/ with explicit language suffixes.

Update README.md with useful new terms, definitions, preferred translations, evidence, and unresolved terminology. Keep provisional guesses separate from verified spellings. Do not overwrite unrelated glossary entries or modify unrelated presentations.

Validate the complete SRTs, review the diffs, and prepare the actual deliverables. Prefer committing the SRT files directly. If automation is necessary, explain it and obtain explicit approval before adding it. Obtain any required confirmation for the exact commit contents, then commit and verify the resulting files on GitHub.

Finish with links to the corrected SRTs and verified commit, a brief glossary-update summary, and any remaining uncertainty or audio-review limitation. Do not report a queued workflow as completed delivery.

## Short continuation prompt

In jonathaniscarroll/rise-transcripts, read the current README.md and AGENTS.md first. Correct and translate [SOURCE PATH] against [EXISTING TRANSLATION PATH, IF ANY] into [TARGET LANGUAGE]. Follow the repository workflow, preserve timestamps and source files, update the README glossary with sourced decisions, and prepare complete SRTs in corrected/. Make routine editorial decisions. Obtain required commit approval, commit the approved changes, and verify the actual output files before reporting success.

## Glossary or consistency review

Read the current README.md, AGENTS.md, and [FILE PATHS] in jonathaniscarroll/rise-transcripts. Review the requested files for consistency with the shared glossary. Separate genuine errors from context-dependent terminology and provisional readings. Propose only supported changes; do not make blanket replacements. Update the glossary with evidence and exceptions, validate any revised SRTs without changing timestamps, and obtain required approval before committing. Report exactly what changed and what remains unresolved.
