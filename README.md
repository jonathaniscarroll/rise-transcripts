# RISE Symposium subtitle correction and translation

This repository holds source presentation subtitles and corrected translations. Use the original-language transcript as the reference for meaning; repair clear transcription errors before translating. Preserve the speaker's voice, arguments, self-identification, and intended meaning. A subtitle edit is not a historical fact-check.

## Required first step for every task

Read the current version of this README, including the glossary and unresolved terms, before every translation, correction, or review. Also read AGENTS.md, STATUS.md, the requested source and target files, and any relevant existing correction script or review notes. Do not rely on an earlier chat, a cached glossary, or filenames alone to identify the spoken language.

This document is the project's shared terminology record. Update it when a task establishes a useful term, name, translation decision, or unresolved ambiguity. Read the updated version again when starting the next task. A README cannot force an unrelated future chat to load it: use a prompt from PROMPTS.md to make that requirement explicit.

## Repository layout

- Root SRT files: original inputs. Do not overwrite, rename, or delete them without explicit approval.
- corrected/<speaker>-en.srt and corrected/<speaker>-fr.srt: corrected deliverables. Use -es or another appropriate language code when required; do not assume every pair is English/French. For Julio the original is Spanish (julio-es.srt) and the existing translation is English (julio-en.srt).
- corrections/<speaker>-<lang>.txt: reviewed cue-level corrections that the generator applies to a root SRT file (see below).
- scripts/: reproducible correction or validation scripts.
- .github/workflows/: automation. Inspect relevant workflows before changing files that may trigger them.
- README.md: workflow, glossary, and unresolved terminology.
- AGENTS.md: short instructions for assistants working in the repository.
- PROMPTS.md: copy-ready requests for future tasks.
- STATUS.md: list of completed, in-progress and to-do transcripts. Update it in the same commit as each batch of corrected files.

Keep existing filename spelling and case for source references. Ignore files beginning with ._ when pairing transcripts; do not delete them as part of a translation task. Do not create empty subtitle files, abbreviated transcripts, or scripts in place of the requested SRT deliverables.

## Workflow

1. Read the current project instructions and glossary. Inspect repository contents, the destination branch, existing outputs, and automation. Identify the presentation, speaker, original language, reference transcript, and translation direction from content and available context. Resolve only consequential ambiguities with the user.
2. Read both transcripts in full. The GitHub connector cuts off files longer than about 30 KB, so ask the user to attach long SRT files in chat; the attached copies load into the analysis sandbox. Check that an attached file's git blob hash (SHA-1 of 'blob <size>' + NUL + bytes, including any UTF-8 byte order mark) equals the repository file's SHA before relying on it. Never treat a partial tool response as a complete transcript.
3. Correct the original-language transcript first. Fix clear speech-recognition errors, punctuation, names, and accidental repetition. Do not turn conversational speech into an essay or remove meaningful qualifications, humour, or audience exchanges. Do not rewrite an unusual historical claim merely because it seems doubtful.
4. Translate or revise the target against the corrected source, working across whole sentences and nearby cues. Use natural Canadian French for French outputs and Canadian English for English outputs unless instructed otherwise. Avoid literal translations of place names, institutions, idioms, or specialist terminology. Preserve meaningful changes between 'I', 'we', and 'they'. Determine grammatical gender from the relevant speaker or quoted person, not a blanket rule for the entire recording.
5. Consult the glossary while editing. Verify consequential names and specialist terms against appropriate sources when necessary. Prefer the speaker's own materials, the symposium programme, community or institutional sources, and specialist references. Public spelling evidence does not establish exactly what was spoken.
6. Handle uncertainty conservatively. Do not invent a proper name, nation, reserve, statistic, legal title, or missing phrase. Keep recoverable wording and use a short uncertainty marker only where needed. State whether uncertainty comes from the supplied transcript or audio review. Without a recording, do not claim that a passage was inaudible. Do not describe a text-only edit as audio-verified.
7. Preserve each file's original cue numbers and timestamps by default, even when the two languages have different cue counts. Do not force a one-to-one cue alignment. Revise within the existing cues where possible; check sentence continuity and meaning across boundaries. Any redistribution of text still needs playback review for precise synchronization. Retiming, merging, or splitting cues requires explicit permission.
8. Update the glossary with new decisions and unresolved terms, including evidence and the presentation/timecode where useful. Keep verified spellings, project conventions, and provisional readings separate. Do not promote a guess into a rule because it appeared in an earlier corrected file.
9. Validate the complete outputs. Check sequential cue numbers, expected cue counts, SRT timestamp syntax, positive durations, nonempty text, and exact timestamp preservation when retiming was not authorized. Flag pre-existing overlaps, new overlaps, excessive reading speed, and awkward line breaks. Aim for two display lines and roughly 42 characters per line where feasible; these are project review targets, not certification to a broadcaster's specification. Never drop content merely to pass a formatting check. When the source files are available in the sandbox, run scripts/apply_corrections.py on a copy and diff every changed cue before committing.
10. Review the diff against the originals and prior corrected versions. Ensure nothing is missing, duplicated, reordered, silently fact-checked, or left as machine-translation nonsense. When a whole-cue correction row replaces a cue, confirm that every original word that should survive is still present: such a row replaces the whole cue, including lines the editor did not retype. Prefer word-level rows for small fixes. Report unresolved uncertainty markers and whether audio was checked. Mark work as an editorial draft until the required review is complete.
11. Prepare the corrected SRT files and relevant documentation changes. Obtain any confirmation required by the connector before committing the exact approved content. Prefer direct file commits; use generation workflows only when appropriate and explicitly approved. Do not add automation or broaden token permissions silently.
12. Verify the actual repository results after committing. If a workflow generates the files, read the generated SRT files back from GitHub and compare them with the originals, not just the workflow commit. If the connector truncates the read-back, compare the generated files' blob hashes with the tested sandbox output (a matching hash proves the files are identical) and say which method was used. Report the output paths and verified commit. Never say 'uploaded', 'committed', or 'finished' when the action is only proposed, queued, or unverified.

## Generation automation

Two generators exist. Both write only to corrected/ and read the untouched root files.

- Tonya (older, specific): scripts/correct_tonya.py with .github/workflows/correct-tonya.yml generates corrected/tonya-en.srt and corrected/tonya-fr.srt. The script checks the original input hashes and expects 902 English cues and 999 French cues. Do not run it on another presentation or treat its hard-coded substitutions as a general translation system. It can overwrite Tonya's corrected outputs when rerun. Tonya's outputs are editorial drafts, not an audio-certified gold standard.
- Patch-based (general): scripts/apply_corrections.py with .github/workflows/apply-corrections.yml. For each corrections/<speaker>-<lang>.txt it checks the source file's git blob hash and cue count, applies the rows in file order, keeps every cue number and timestamp, and writes the @output file. Two row types exist. Whole-cue rows look like SPAN|ANCHOR|NEW TEXT: ANCHOR is a phrase from the first original cue, SPAN is how many consecutive cues are replaced, and ' // ' separates the new text of each cue; a warning is printed when more than 40 percent of the original words are not kept. Word-level rows look like ~|OLD => NEW and change only OLD inside one cue. Matching is case-insensitive for anchors, treats curly and straight apostrophes alike, and collapses line breaks. The workflow runs on changes to corrections/, the script, or the workflow file, and commits generated files to main. If an anchor, hash or count check fails, no file is written.

Updating this README alone does not change any SRT.

## Living glossary and decisions

Status meanings:
- Verified spelling: supported by the named reference; not proof of the spoken wording or an associated historical claim.
- Project convention: preferred translation or editorial treatment for this project, subject to context.
- Provisional: plausible contextual reading; do not apply globally without review.
- Needs audio/context: not resolved; keep out of automatic replacements.

The entries below carry forward decisions and sources from the Tonya, Kim, Dana, Henri and Julio reviews. Their scope and uncertainty are intentional.

| English / source form | French / preferred treatment | Meaning and usage | Status / evidence |
| --- | --- | --- | --- |
| Tonya Paris | Tonya Paris | Presenter's name; not 'Tanya Pierce'. | Verified spelling: S1, S2. |
| Kim Cain | Kim Cain | Presenter; talk 'The Black Default'. | Verified spelling and title: S1. |
| Dana Edmonds | Dana Edmonds | Presenter. The programme title is 'Rhythm Travels Yet Leaves Traces: Remixing the Diaspora'; she says 'Rhythms Travel Yet Leave Traces: Remix in the Diaspora', and the corrected files keep her spoken wording. | Verified name and programme title: S1. |
| Henri Pardo | Henri Pardo | Presenter; actor, writer and director of the film Kanaval. | Verified name: S1; film role: S11, S12. |
| Julio E. Pereyra Silva | Julio E. Pereyra Silva | Presenter; one of the three curators of Montevideo Muntu (the transcripts and translations show 'Julio Pereyra' in some sources). | Verified name and curator role: S15. |
| SamQwan / Sam'Gwan | Preserve the verified chosen spelling in context. | Public artist-name variants exist; the stage-name passage in the transcript is not thereby resolved. | Verified public name, needs audio for the spoken introduction: S2. |
| Eddy Firmin | Eddy Firmin | Symposium participant; do not substitute Eddie without evidence. In Julio's thanks the transcript says 'Eddie', possibly the same person; left as transcribed. | Verified spelling: S1. |
| Wendi Lee Wilson | Wendi Lee Wilson | Symposium participant; Wendi is the documented first-name spelling. | Verified spelling: S1. |
| NSCAD | NSCAD | Preserve the institutional acronym; not NASCAR (recurs in Tonya and Kim). | Verified institution/context: S1, S2. |
| Institute for the Study of Canadian Slavery | Retain the official English name unless an official French name is verified. | Institution named in NSCAD's account of Tonya's residency; do not invent an official French title. | Verified official English name: S2. |
| Foundry Hill | Foundry Hill | Truro community also called 'the Hill'; not 'Founders Hill'. | Verified spelling and local context: S3. |
| Wabasca; Bigstone Cree Nation | Wabasca; retain Bigstone Cree Nation for the official organization; descriptive 'Cris de Bigstone' where appropriate. | Place and nation names, not an adjective meaning 'very big Stone'. A place-name check does not verify a speaker's genealogy. | Verified English names: S4; descriptive French is a project convention. |
| Mi'kmaq / Mi'kmaw / Mi'kma'ki | Preserve appropriate community spellings and distinguish the terms. | Do not treat people, language/adjectival forms, and territory as interchangeable. Check the context and authoritative community usage before changing a form. | Context-sensitive project convention; unresolved cases need a community source or audio. |
| unceded territory | territoire non cédé | Territorial acknowledgement; not 'unseated' or 'territoire déposé'. | Project convention; English acknowledgement context: S1. |
| Black Loyalists | loyalistes noirs | Historical group name; not 'Black lawless'. Plural in 'granted to Black Loyalists'. | Project convention, historical terminology; preserve the speaker's claim. |
| Jamaican Maroons | Marrons jamaïcains | Historical group name; not literal colour terminology. | Project convention, historical terminology. |
| African Nova Scotian / Black Nova Scotian | Néo-Écossais noir / Néo-Écossaise noire, or a context-appropriate descriptive expression | Preserve the speaker's particular self-identification; these are not automatic replacements for every use of African, Black, or Scotian. | Project convention; match grammatical gender and context. |
| African Nova Scotian vs. Afro Nova Scotian | Néo-Écossais d'origine africaine vs. afro-néo-écossais(e) | Kim contrasts the two terms, so the French must keep them distinct. The official French term for 'African Nova Scotian' was not verified. | Provisional project convention (Kim, about 01:20 and 06:35); needs an official French source. |
| Indigenous | autochtone | Default French choice in these presentations; not a claim that every person or community uses identical identity terms. | Project convention. |
| Indigenous Black Canadian (IBC) | IBC; Canadienne noire autochtone (Kim) | Kim's self-chosen term. The transcript's 'IBC and not an S' is read as 'IBC and not ANS' (African Nova Scotian). Identity wording is the speaker's own. | Provisional reading of 'an S' (Kim, about 16:10); needs audio. |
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
| infungibility / infungible practice | Record the presenter's established French term before choosing a preferred equivalent. In Spanish, Julio's transcript has 'infungible' (see the Julio entry below). | Central symposium terminology; do not silently substitute non-fungible-token terminology or collapse theoretical distinctions. | Needs presentation-specific definition and bilingual source. |
| Nnedi Okorafor; Africanfuturism / Africanfuturist | Nnedi Okorafor; africanfuturisme / africanfuturiste | Nigerian-American author who coined the term and distinguishes it from Afrofuturism. The transcript gave 'Nita Okafor' and 'African Futurism / African futurist'; the coined form is one word. Kim says the term is 'capitalized'; keep her wording. | Verified spelling: S5 (Kim, about 05:40 to 06:20). |
| Afrofuturism | afrofuturisme (Spanish: afrofuturismo) | Distinct from Africanfuturism (Kim's source says it focuses on the Black diasporic experience). Julio names it as one of the exhibition's three axes. | Project convention. |
| George Elliott Clarke | George Elliott Clarke | Poet and writer; not 'Eliot'. | Verified spelling: S6 (Kim, about 08:28). |
| Beatrice Chancy | Beatrice Chancy | Verse play and opera by Clarke (libretto); not 'Beaches Clancy'. Keep the title untranslated. | Verified title: S6 (Kim, about 09:39 to 09:49). |
| Measha Brueggergosman | Measha Brueggergosman | Soprano who sang the title role in the opera's premiere; transcript gave 'Misha. Bruce.' | Verified spelling and role: S6; the audio of the two-cue name is not checked (Kim, about 09:53). |
| One Heart Broken Into Song | One Heart Broken Into Song (title kept in English) | Film with a screenplay by Clarke, set in Whylah Falls. Kim says it was never released; that claim is not checked. | Verified title: S6 (Kim, about 08:55). |
| George & Rue | George & Rue (title kept in English) | Clarke's novel about brothers and a crime in Nova Scotia, as Kim describes it. | Provisional title; not source-checked in this task (Kim, about 09:15). |
| Wanda Thomas Bernard | l'honorable Wanda Thomas Bernard | Senator for Nova Scotia (East Preston). Kim reads from her statement; the transcript's 'Sadek' is 'static' ('never been simple, static or easily claimed'), and 'defined by welcome and exclusion, rejection and resilience, struggle and survival'. Kim's reading differs slightly from the printed text; keep Kim's wording where it does. | Verified name and quoted passage: S7 (Kim, about 06:56 to 08:00). |
| First Baptist Church (Toronto); Elder Washington Christian | église baptiste First Baptist; l'ancien (Elder) Washington Christian | Founded in 1826 by Elder Washington Christian and 12 people who escaped slavery; the transcript's '1860 / 26' is 1826, matching Kim's remark that it just celebrated 200 years. | Verified: S8 (Kim, about 02:15). |
| Underground Railroad | chemin de fer clandestin | Standard Canadian French for the historical network; not 'métro'. | Project convention. |
| Adinkra | adinkra | West African symbols; transcript gave 'a drink of symbols' and 'intricacies'. | Provisional (Kim, about 13:09 and 13:23); needs audio. |
| Black Death; Red Earth; Looking Back While Moving Forward; Visual Biography; The Funeral for the N-word; The Black Default | Keep the English titles; add a short descriptive translation only if needed | Kim's artwork and presentation titles. 'Black Death' is a painting title here, not the plague; French must not translate it as 'la peste noire'. The French title of the presentation is 'The Black Default' in guillemets. | Provisional titles (capitalization inferred from the spoken titles); needs the slide deck or audio. |
| WIF Club (West Indian Federation) | club WIF; West Indian Federation | Toronto social club where Kim's parents went; transcript gave 'the with club'. | Provisional reading of 'with' (Kim, about 03:47); needs audio. |
| 'to group people' (not 'to gather people') | regrouper les gens selon leurs traits physiques | Social-construct passage on racial labels. | Provisional reading (Kim, about 01:12); needs audio. |
| Manu Dibango; 'Soul Makossa' | Manu Dibango; « Soul Makossa » (title kept in English) | Cameroonian musician and his 1972 song. The transcript gave 'Manuel de Bango', 'soul McCoy' and 'makeup'; 'Makossa' also names the chant that Dana says was borrowed. | Project convention: widely documented spellings, not source-checked in this task (Dana, about 01:51, 11:07 and 28:03). |
| Amelia Dawley; Mary Moran; Lorenzo Dow Turner; Mende | Amelia Dawley; Mary Moran; Lorenzo Dow Turner; le mende | Gullah woman recorded by Turner in Harris Neck, Georgia, in 1933 singing a Mende funeral song; Mary Moran is her daughter. The transcript gave 'Melia Dolly' and 'amended'. Dana's 'that's not her daughter, Mary' was changed to 'that's her daughter, Mary' because the sources say Mary Moran is Amelia Dawley's daughter. | Verified names, language and relationship: S9, S10. The 'not' versus 'now' wording needs audio (Dana, about 09:50). |
| itutu ('mystical coolness') | l'itutu; « fraîcheur mystique » (mystical coolness) | Yoruba aesthetic of composure and coolness under pressure; the transcript gave 'Uraba', 'E22' and 'E2' and 'Euro Europa coolness'. French keeps the Yoruba word and glosses it once. | Provisional: spoken form not audio-checked, and the term was not read from a cited source in this task (Dana, about 22:07 and 27:06). |
| Clyde Stubblefield; 'Funky Drummer'; LL's 'Mama Said Knock You Out' | Clyde Stubblefield; « Funky Drummer »; « Mama Said Knock You Out » | Drummer and break that Dana says was sampled; the transcript gave 'Clyde Double Field', 'Clyde Stover Field', 'funky dumb drummer' and 'El Mama said knock you out'. The claims about credit and payment are Dana's and are not fact-checked. | Project convention: names not source-checked in this task; 'LL's' is a provisional reading of 'El' (Dana, about 14:09 to 15:05). |
| 'Wanna Be Startin' Somethin'' / Thriller; Quincy Jones | « Wanna Be Startin' Somethin' », sur Thriller; Quincy Jones | Song whose chant Dana says was borrowed from Makossa; the transcript gave 'wanted to be starting something up and thriller'. The lawsuit and settlement claims are Dana's, not fact-checked. | Provisional title (Dana, about 28:14). |
| Soul Train; Don Cornelius; DJ Kool Herc; Kurtis Blow, 'The Breaks'; Frankie Knuckles; The Warehouse | Keep names and titles; 'Soul Train' without translation | Hip-hop and house music figures and places Dana names; 'the hippest trip in America' is Soul Train's tagline (transcript: 'hippies trip'). Dana's dates (for example house music in the 1970s) are hers and are not fact-checked. | Project convention: not source-checked in this task. |
| house, house mother / house father, ballroom, realness, cipher, B-boys / B-girls | house; « house mother » (mère de la maison) / « house father » (père de la maison); ballroom; « realness »; cipher (le cercle); B-boys / B-girls | Ballroom and hip-hop community terms. Do not translate 'house' as 'maison' when it means house music or a ballroom house, and do not use 'mère au foyer'. | Project convention. |
| sampling / sample / trace | échantillonnage / échantillon / trace | Dana uses 'trace' for what remains and 'sampling' for the practice; keep the pair consistent. | Project convention. |
| Kanaval (film); Rico; Erzulie; Rayan Dieudonné | Kanaval; Rico; Erzulie; Rayan Dieudonné | Henri's 2023 film, which centres on Rico, a young boy who emigrates with his mother Erzulie from Haiti to a small town in Quebec. Rico is played by Rayan Dieudonné, so the transcripts' 'Ryan' is 'Rayan'. In the talk Henri names the actor only as 'Ryan', so the surname is kept out of the subtitles. | Verified: S12 (Henri, about 12:09 and 13:29). |
| Zab Maboungou | Zab Maboungou (written 'Zab' in the subtitles, as spoken) | Montreal choreographer, dancer and founder of Compagnie Danse Nyata Nyata; Henri says 'she'. The French transcript's 'chorégraphié un danseur' is corrected to 'la chorégraphe et danseuse Zab'. | Probable identification from context; the spoken name is only 'Zab' (Henri, about 05:09). Evidence: S13. |
| Nèg Mawon (maroon) | Nèg Mawon; des marrons | Haitian Creole term for a runaway slave and revolutionary figure; the transcripts gave 'neck Mahone', 'Nygma' and, in French, 'bordeaux'. 'Nèg' (man) is also the word Henri discusses as the 'n word back home'. | Provisional spelling, fits the passages on the call to revolution and 'maroons everywhere' (Henri, about 22:07, 25:33 and 25:37). |
| lwa; Ezili (Ezili Dantor) | lwa; Ezili | Spirits of Haitian Vodou that 'ride' a person like a horse; Ezili Dantor is the warrior spirit with scars on her cheek who defends women and children. The transcripts gave 'lua', 'Lula', 'easily', 'Silly' and, in French, 'Le bête'. | Verified background: S14. Reading of 'Lula' and 'easily' as Ezili is provisional (Henri, about 09:13, 22:47 and 23:08). |
| lakay | « Lakay » | Haitian Creole for 'home', which Henri says derives from 'la case'; the transcript gave 'LA' and 'La Casa, the cage'. Whether he said 'case' (hut) or 'cage' is unresolved. | Provisional (Henri, about 14:59). |
| Meisner technique; Neighborhood Playhouse | technique Meisner; Neighborhood Playhouse | Acting technique and school Henri names; 'acting is doing'. | Project convention: not source-checked in this task (Henri, about 02:05). |
| the D.R. (Dominican Republic) | la R.D. (République dominicaine) | The transcripts gave 'Dr.', 'a doctor' and 'Doctor Who' for 'D.R.'; the French also gave 'chez un médecin'. The film was shot in the Dominican Republic and Canada; Santo Domingo is Henri's own mention. | Verified shoot country: S12 (Henri, about 17:22 to 20:05). |
| Montevideo Muntu; MUMI (Museo de las Migraciones) | Montevideo Muntu (title kept); Museo de las Migraciones (MUMI) | Participatory exhibition on Afro Montevideo for the city's 300th anniversary; opened 23 May 2024. 'Muntu' is the Bantu term for 'person', which Julio links to Bantu philosophy. The transcripts gave 'Montu', 'Mundo' and 'Montevideo Montu'. English: 'Museum of Migrations'. | Verified: S15 (Julio, about 01:04, 02:56 and 03:54). |
| sanseviera / sansevieria; espada de San Jorge | sanseviera; « espada de San Jorge » (Saint George's sword) | The plant at the centre of the exhibition. The transcripts gave 'San Severa', 'san severas' and 'the severe plant'; 'San Salvador' in the interpreter's English is left as transcribed. In English the form 'sansevieria' is used. Spanish: espada de San Jorge, as Julio says it is called in Uruguay and Brazil. | Provisional spelling of the plant name; the common name is from Julio's own explanation (Julio, about 00:52, 04:22, 13:42 and 31:12). |
| infungible (Spanish) | infungible (Spanish form); keep the symposium's term in other languages unless an official equivalent is chosen | Julio says the term the organizers chose for the meeting 'worked' for his exhibition because the plant stayed alive as it passed from nursery to museum to homes. The transcripts gave 'infundirle', 'infusing you', 'infuse you' and 'to instill'. | Provisional: inferred from context and the symposium's theme; needs audio (Julio, about 17:00, 21:42 and 22:26). |
| Nuestra Raza | Nuestra Raza (title kept) | Afro-Uruguayan periodical (1917, then 1933 to 1948). Julio calls the oldest book in the exhibition a compilation of this newspaper; the date he gives is 1920 and is left as spoken. The transcripts gave 'our race' and 'Okay Race'. | Verified title: S16 (Julio, about 10:15 to 10:26). |
| Changó, el gran putas; Manuel Zapata Olivella | Changó, el gran putas (title kept in Spanish); Manuel Zapata Olivella | Novel by the Colombian writer; the transcripts gave 'El Gran Putas de Manual Zapata' and 'The Great Whores of Manual Zapata'. Julio refers to its idea of 'mundo' (world) linking the living, the dead, animals, plants and objects. | Verified title: S17 (an excerpt only; Julio, about 17:50). |
| Luiz Rufino | Luiz Rufino | Brazilian pedagogue whom Julio cites on the crossroads (encruzilhada) as a field of invention; the transcripts gave 'Luis Rufino'. The Brazilian spelling is used. | Project convention: not source-checked in this task (Julio, about 15:50). |
| Lélia Gonzalez | Lélia Gonzalez | Brazilian intellectual named in the children's comics and books passage; the transcripts gave 'Lelia González'. | Project convention: not source-checked in this task (Julio, about 11:08). |
| Nicolas Bourriaud (relational aesthetics) | Nicolas Bourriaud; esthétique relationnelle | The reading 'Nicolas Bourriaud' replaces 'Nicolás' because the next lines discuss 'relational aesthetics' and art opening 'social interstices'. Julio's wording is not checked against Bourriaud's text. | Provisional (Julio, about 20:03 to 20:35). |
| lengua de suegra (mother-in-law's tongue) | « langue de belle-mère » (mother-in-law's tongue) | The nickname of the plant that an audience member says is also used in her home; the transcript gave 'lengua segura' and 'safe language'. Julio adds that his wife is a feminist and does not let him say it. The French form is a suggested equivalent, not verified. | Provisional: needs audio (Julio, about 31:12 to 31:29). |
| Ogún (Ogun) | Ogún (Spanish); Ogun (English) | Orisha associated with the plant and with protection, as Julio says. | Project convention: not source-checked in this task (Julio, about 13:42). |

### Evidence used for entries

S1: NSCAD, RISE Symposium II programme (speaker names, talk titles and schedule): https://nscad.ca/rise-symposium-ii/

S2: NSCAD artist profile, including public artist name and residency institution: https://nscad.ca/this-artist-wants-to-open-the-first-black-owned-art-gallery-in-the-hrm/

S3: Colchester Historeum, African Nova Scotian History in Truro and Colchester, including Foundry Hill: https://colchesterhistoreum.ca/cmsb/uploads/african-nova-scotian-history-part-i-and-part-ii-combined-9-august-2023.pdf

S4: Bigstone Cree Nation, official website: https://www.bigstone.ca/

S5: Nnedi Okorafor, 'Africanfuturism Defined': http://nnedi.blogspot.com/2019/10/africanfuturism-defined.html

S6: George Elliott Clarke, performances list (film, opera and libretto credits): https://www.georgeelliottclarke.net/performances-full-list ; Canadian Encyclopedia entry for Clarke (Beatrice Chancy premiere with Measha Brueggergosman): https://thecanadianencyclopedia.ca/index.php/en/article/george-elliott-clarke

S7: Senator Wanda Thomas Bernard, 'Welcome and exclusion, struggle and survival' (Senate of Canada, 10 July 2026): https://sencanada.ca/en/sencaplus/opinion/welcome-and-exclusion-struggle-and-survival-reflections-on-being-canadian-senator-bernard/

S8: First Baptist Church Toronto, Black history page: https://www.fbctoronto.ca/black-history

S9: Harris Neck Land Trust, 'Amelia's Song' (1933 recording by Lorenzo Turner; Amelia's daughter Mary Moran; Mende funeral song): https://harrisnecklandtrust.org/amelias-song

S10: Smithsonian Magazine, 'How the Memory of a Song Reunited Two Women Separated by the Trans-Atlantic Slave Trade' (29 February 2024): https://www.smithsonianmag.com/history/how-the-memory-of-a-song-reunited-two-women-separated-by-the-trans-atlantic-slave-trade-180983864/

S11: Radio-Canada, 'Kanaval : d'Haïti au Québec, le déracinement à hauteur d'enfant' (3 May 2024; read as a search-result excerpt): https://ici.radio-canada.ca/nouvelle/2069718/kanaval-film-henri-pardo-haiti-quebec

S12: Wikipedia, 'Kanaval (film)' (director, cast, plot summary, Dominican Republic and Canada shoot; read in full): https://en.wikipedia.org/wiki/Kanaval_(film)

S13: Compagnie Danse Nyata Nyata, about Zab Maboungou (read as a search-result excerpt): https://www.nyata-nyata.org/en/zab-maboungou

S14: Wikipedia, 'Ezili Dantor' (read as a search-result excerpt): https://en.wikipedia.org/wiki/Ezili_Dantor

S15: Intendencia de Montevideo, 'Exposición Montevideo Muntu' (opening 23 May 2024 at the MUMI; curators Fernanda Olivar, Julio Pereyra and María Nela Lebeque; read as a search-result excerpt): https://montevideo.gub.uy/noticias/sociedad/exposicion-montevideo-muntu ; MUMI exhibitions page: https://mumi.montevideo.gub.uy/exposiciones ; arteinformado listing with 'Julio E. Pereyra Silva': https://www.arteinformado.com/agenda/f/montevideo-muntu-241864

S16: Wikipedia (es), 'Nuestra Raza' (Uruguayan periodical, 1917 and 1933 to 1948; read as a search-result excerpt): https://es.wikipedia.org/wiki/Nuestra_Raza ; Redalyc article on the periodical: https://www.redalyc.org/journal/5255/525558151012/

S17: Memorias, Congreso Internacional Negritudes Latinoamericanas (excerpt that names 'Changó, el gran putas'; the author attribution to Zapata Olivella is general knowledge and was not read in this source): https://www.academia.edu/79097008/MEMORIAS_CONGRESO_INTERNACIONAL_NEGRITUDES_LATINOAMERICANAS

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

## Speaker notes

- Tonya Paris: uses she/her; French uses feminine agreement for her own statements.
- Kim Cain: speaks of herself as a Black woman; the existing French translation used masculine agreement for her own statements, which the corrected French changes to feminine. Timecodes cited above are approximate.
- Dana Edmonds: speaks of herself as a woman (nervous, 'when I was a little girl', 'I'm 59'); the existing French mostly used feminine agreement but missed several places (for example 'désolé', 'déçu', 'devenu musicien', 'sorti'), now corrected. Her sister is in the room.
- Henri Pardo: speaks of himself as a man ('a man', 'my son Noah'); the existing French used feminine agreement once ('spirituelle'), now corrected. He sometimes addresses audience members and his mother in the second person, and he switches between 'you' and 'vous' in the French, so check who is addressed before changing a pronoun. He mentions reverting to French.
- Julio E. Pereyra Silva: speaks Spanish and refers to his wife and daughter ('mi esposa', 'mi hija'). An interpreter and colleagues interject in English and Spanish, so both files mix the two languages; interpreter passages were left as transcribed except for clear name and term fixes. In the English file a grandmother is 'she' (her gender comes from the Spanish 'mi abuela'), and the three curators are described as Black.

## Unresolved items carried from Tonya

The spoken artist-name introduction; the opening greeting and pronunciation commentary; unidentified nation/reserve/lake names; the Matthew/Mathieu de Costa name variants and burial-place wording; programme and residential-school names; several family names; the museum-display title; and medicinal-practice names need audio or additional context. The Taurus, Tracadie, Eskasoni/Shubie, Westphal, and tinctures readings should not become blanket substitutions. Public place-name evidence and phonetic plausibility are not the same as an audio check.

Preserve the distinction between editorial repair and factual review for claims about ancestry, Indigenous citizenship, reserve counts, settlement chronology, Membertou, da Costa, land rights, and laws. If factual review is requested, document it separately rather than silently changing the subtitles.

## Unresolved items carried from Kim

'Upper Air Monastery' (schoolhouse place, marked [place name unclear]); 'Anna' (place where Kim's mother is from, marked); the school name (transcript gave 'Ashley Jefferson', marked); the 'David Woods' exhibition and its title (the transcript's 'in this place show' may be a title; left as spoken in English and marked [titre incertain] in French); the Wikipedia term in 'black engineering ingenuity' (marked [term unclear]); the surname 'Ash' for the photographed students; the spoken form of 'Paramount' (venue); 'red clay' versus 'Red Earth'; whether 'he went through all of the symbols' meant 'we' (changed to 'we'); and who 'didn't know that there was slavery here in Canada' (the subject is missing, so the French uses an impersonal 'on'). The 'with club' to WIF Club, 'gather' to 'group', Adinkra, and 'an S' to ANS readings need audio before they become rules. The 'Honourable Wanda Thomas Bernard' passage was checked against her published text, but Kim's spoken version differs slightly in places and was kept as spoken.

## Unresolved items carried from Dana

The dance name and the phrase 'sick, sick Lily' (marked [phrase unclear]; the dance was perhaps 'shake' plus a word, and the Zulu 'Lele' passage is related); the venue 'the fly center' and the equipment word 'Emax' (marked); the phrase 'the whole point was the disc' (marked); 'Sound off, my sister remembers or not' (changed to 'Not sure if my sister remembers or not'); 'around 60 or 6 years old' (changed to '5 or 6' because she says she is 59 and the song is from 1972); the Mary Moran interview clip, about 08:44 to 09:30, whose transcription is unreliable (marked at its first cue, otherwise left as transcribed); the rhythm name after 'It's called' and the counting passage '3123 121231 2312' (name marked, count left as transcribed); the film 'North Rejoice' (marked [title unclear]); 'what's boiled' (marked); 'the backtest' (read as 'back to the'); 'Stanley messed me up' (not resolved; Stanley Wany is another presenter); 'LL's' for 'El'; 'above the Jackson 100%' (read as 'about the Jackson 5— 100%', the '100%' possibly being her sister's reply); and the unfinished ending at 31:01. The attribution of 'I find sampling as archival' is unclear, so the French drops the guillemets that implied the drummer said it. The English transcript has 443 cues and the French 453; neither was re-segmented.

## Unresolved items carried from Henri

Marked in the files: 'Baloo' in the westerns remark; 'monarch' before 'my ego' (about 02:31); the Montreal district ('EST', about 05:23); 'Machias' in the carnival costumes (possibly papier-mâché); the word after 'lens' and 'Tarik' near the start of the carnival clip (about 21:29 to 21:49; 'Arawak ... without the H' is left as transcribed); '203 hundred years old' (about 22:55); 'Monsieur. Say' in the domino scene (about 24:02); and the French rendering of 'my first aid' (about 19:09; possibly 'first AD', so the French is marked). Not marked but doubtful: 'Universidad' for the school (about 00:10); 'God is Haiti within me' (possibly 'the gods of Haiti'); 'on page D, but sand' (about 04:37); 'He's not fun' (about 15:16); 'Pinon' (about 16:02); 'We la Concorde' (about 25:23); and 'put it in the border' (read as 'bordel'). The readings 'lwa' for 'lua', 'It'll ride you' for 'Silly will ride you', 'Ezili' for 'Lula' and 'easily', 'Nèg Mawon' for 'neck Mahone' and 'Nygma', and 'Molière' for 'Malaya' are provisional and need audio. The attribution in the heritage passage (who says 'your heritage is poverty, trauma' and who says 'I got a son', about 10:00 to 10:10) is a judgement call in the French. The English transcript has 473 cues and the French 472; neither was re-segmented. Henri's factual claims (for example about the young actor's journey, the kidnapping remark and the carnival history) are his own and were not fact-checked.

## Unresolved items carried from Julio

Marked in the files: the musicians 'Martiño Dávila', 'Tótem' and 'Dayan Boric Golden Heights' (about 12:19 to 12:32); the Brazilian author 'Márcio de Jabón' (about 13:28); the word 'la era' in 'La planta de la era no resuelve sus tensiones' (about 16:14); and the missing word before 'no es lo inmutable' (about 16:20). Not marked but doubtful: 'Eddie' (and 'Eddie Trading') in the thanks (about 00:14 and 00:27); 'Ella es de estar' (about 04:18); 'Si tienes todo mi te use' (about 05:17); the 'Si en España colocamos 300 libros' exchange (about 08:29); the date 1920 for the oldest book (about 10:01); 'cross line' for the crossroads (about 15:57 to 16:02); 'En otros estudiamos a la tierra' (about 29:47); and the closing exchange about feminist and 'féminas' (about 31:27 to 31:39). The readings 'infungible' for 'infundirle', 'lengua de suegra' for 'lengua segura', 'Al ser arrancada' for 'No ser arrancaba', 'Nicolas Bourriaud' for 'Nicolás', 'Luiz Rufino', 'Ogun' (spelled 'Ogún' in Spanish), 'casi no había puertas' for 'casi novia puertas', and 'What do we have in common' for 'What do we have income' are provisional and need audio. In the English file, 'doors' and 'curtains' follow the corrected Spanish rather than the interpreter's garbled English. The English interpretation passages are largely unreliable and were not rewritten. The Spanish transcript has 543 cues and the English 507; neither was re-segmented. Julio's factual claims (for example the 300 books for the 300th anniversary and the dates of Nuestra Raza) are his own and were not fact-checked.

## Completion message

State which source and target were processed, the corrected file links and verified commit, whether timings were preserved, whether audio was checked, and any unresolved issues. If a write is awaiting approval or an action has not completed, report that status plainly. Avoid claiming all future sessions will remember this policy without reading the repository.
