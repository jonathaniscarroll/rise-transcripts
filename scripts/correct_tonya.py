from pathlib import Path
import hashlib, re, textwrap

# Editorial subtitles, not audio-certified transcripts or a historical fact-check.
# Retain original cue IDs and timestamps. Flag uncertain words instead of inventing them.
def load(name, sha):
    raw = Path(name).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == sha, 'Source changed; review corrections'
    return [b.splitlines() for b in re.split(r'\n\s*\n', raw.decode('utf-8-sig').replace('\r\n','\n').strip())]

def patch(cues, data):
    for row in data.strip().splitlines():
        key, text = row.split('|',1)
        bounds = list(map(int,key.split('-')))
        a,b = bounds[0],bounds[-1]
        words = text.split()
        weights = [max(1,len(' '.join(c[2:]))) for c in cues[a-1:b]]
        p = total = 0
        for j,w in enumerate(weights):
            total += w
            q = max(p+1,min(round(len(words)*total/sum(weights)),len(words)-(len(weights)-j-1)))
            cues[a+j-1][2:] = [' '.join(words[p:q])]
            p = q

EN = '''
4-6|In Mi’kmaw, we use “kwe”. You’ll see it spelled K-W-E, but the K sounds like a G. [Unclear.]
8|gathered in the ancestral and unceded territory of the Mi’kmaq people.
13|labour, resistance, families and communities helped shape this province,
19|two separate peoples, two separate struggles and two separate identities.
45|I am Tonya Paris, also known as [name unclear] the Artist.
50|My roots reach into Foundry Hill in Nova Scotia.
53|My Indigenous ancestry connects me to both the Mi’kmaq and the Cree people.
54|My mother is from Wabasca, Alberta, so we are Bigstone Cree based on that.
55-56|And she is also Mi’kmaw from Pictou Landing, so we are considered Mi’kmaw from that.
62|And, as Wendi said, there were more. It’s a history written across the land.
66|Nova Scotia recognizes 52 Black communities, representing generations
74|From North Preston, East Preston, Cherry Brook, Hammonds Plains to Beechville,
79|Their histories reflect different waves of Black-descended
82|Jamaican Maroons brought to Nova Scotia in 1796.
83|Black refugees following the War of 1812 and subsequent
88-90|I’m not related to Wendi, but we have overlapping people that we’re related to. I’m not related to Kim, but we have overlapping people that we’re related to.
119-120|And the reason I say Indigenous is because Mi’kmaq are not the only Native people in Nova Scotia.
123|You only ever hear of the Mi’kmaq,
125-126|and the Maliseet and [name unclear]. And with [name unclear], you really now see them in
132-134|If you were from [reserve name unclear], from the Mohawk Nation, and you came here as a woman, as a Mohawk woman, and you married a Mi’kmaw man, you are now considered Mi’kmaw.
137|She doesn’t have the bloodline of the Mi’kmaq people.
140|and Indigenous is the acceptance level.
142|So I was never too Native to be Black, but I’m always too Black to be Native.
155|of [lake name unclear] for 48 years, in Alberta.
164-165|We were the first, and they used Chief Membertou, who was a métis man, not a Mi’kmaw man—a métis man.
178|Matthew DeCosta was buried in [place name unclear]. Why?
180|be buried in [place name unclear] if he wasn’t from here?
197-198|I actually met Eddy because I came in as artist-in-residence for NSCAD, for the Institute for the Study of Canadian Slavery.
214|regardless of whether you were a Black Loyalist,
224|But that’s the whole setup. It’s systemic.
231|Kim a little later, but I use a different identity
237|My mom comes from the rez. I’m status, so there are things that I am able to do
254|reserves, they’re inland,
257|Mi’kmaq people
263|because the British won, of course.
272|This land was all Mi’kma’ki.
273|Yes. The Mi’kmaq people had established communities, government, governance,
275|and responsibilities to the land and waters over these
280-281|When Black-descended people arrived in Nova Scotia through slavery, military service, migration and displacement,
291-293|The colonial system sought to control the land, labour, movement, identity and belonging. Indigenous communities experienced treaty violations, land dispossession, reserve restrictions and assimilation policies.
295|in land practices, unequal education and systemic exclusion.
297-298|Still racism all around, but we were a little bit more free to move. The Mi’kmaq people couldn’t leave the reserve
306|wouldn’t have intermixed with the people that were already here.
317|is that most of the Indigenous people also have a Black grandparent.
321-322|And almost every single one of us can trace our beginnings to Guysborough and Tracadie.
325|that we trace it back to Tracadie and Guysborough County.
326-327|And then they moved to Truro and founded another Black community in Truro, which is Foundry Hill, and started from there.
332-333|Although, if you look, we have Parises that are in Africville, Parises that are in Windsor, Parises that are in Cape Breton.
337|Okay. And in Truro,
343|And I say, “I’m Tonya Paris,” they’ll say, “Are you one R or two Rs?”
367|And even when no official document
380|Well, both of my grandparents—my great-grandparents—are listed as
395|The Black community has always been welcoming and has always been
402|I’m a Taurus, and we don’t do that.
421-422|And myself, my mom, and my two oldest sons, we all work within community support networking.
428|both communities see us, I think, at that moment for who we are.
430-431|last Wednesday for my [programme name unclear] at Diamond Bailey. That’s an Indigenous transitional house, right?
434|So I’m just seen as Black. No one questions it.
452|And so now the child will inherit either the Black or Mi’kmaq ancestry,
465|My grandmother just passed two years ago, and she was 94 years old.
478|She was in [school name unclear] residential school from five to fourteen.
480|in us the identity of who we are. Right.
482|When I speak about Foundry Hill in Truro and North
489|Truro is more than a town on a map.
493|raise questions that deserve more serious historical attention.
502|Her name is Michelle, and she was raised completely as [unclear].
504|woman that she thought was her grandmother is from Guysborough.
513|Because I constantly hear, “There’s no such thing as a Black Indian.”
521|that they had in the Nova Scotia Museum of History was the [display name unclear].
551|Again, I’m a Taurus, so we just don’t do that, right?
553|Be as loud in your apology as you were in your [word unclear] for me.
557|have traditionally researched these populations separately.
562|in the [place name unclear] areas, as well as the entire HRM. Other historical and architectural—
566|including our children playing together, long-standing social connections.
590-591|cultural practice, and responsibilities passed through generations. For historic Black communities,
621|My grandmother is Cree.
646|And, you know, women have always liked our men.
655|My grandmother said the [word unclear] that they had.
657-660|You know, and so when its residents were displaced and the buildings demolished in the 1960s, the loss was not just physical. It disrupted the community’s ability to remain connected to its land and to pass that place on to future generations.
665|There’s too much water under the bridge for it to ever kind of pan out,
695|That was one big reserve, and it was part of the Preston townships.
711|And they were removed and put in Eskasoni and Shubenacadie.
712-713|And if you look at Eskasoni and you look at Shubie, and you look at the last names of those people,
715-718|Preston, Cherry Brook and Lake Loon. They’re Johnsons, Bernards, Brooks, Julians, [surname unclear], Downeys. But they spell it with an I instead of a Y. Kelsey with a Y instead of an I.
723-724|So again, even with my last name, Paris, with two Rs or one R, right? So the Black family originally had two Rs. We all did.
726|and took the R out because he didn’t want to be associated with them anyway.
728|branch of family that has one R, but it’s all the same family, right?
736|So everyone’s like, “How did you get the light son?”
754|he passed away, he said to me that he was born an Indian
759|She told us she was [word unclear] every day, though,
763|because East Preston had witches, and you couldn’t be in East Preston
772|and not make their tinctures and all those different things.
773-774|But there are a group of us that actually—[name unclear] actually goes back into the history of that and started remaking the tinctures
785|Nova Scotia’s recognition of 52 historic Black communities matters.
788|They are a foundational part of it all.
789|But I would challenge us to think beyond those signs.
793|But we need to have, I think, these conversations.
794|We were in Tracadie a few months ago, and we were having these conversations,
820-821|from the public record. An installation can make the absence of a community visible.
846|old, and I remember when Black history wasn’t a month.
899|is where they become part of a larger story.
901|And so we’ll just leave it there. [Unclear.]
'''
FR = '''
4-6|En mi’kmaw, on utilise « kwe ». Cela s’écrit K-W-E, mais le K se prononce comme un G. [Passage incertain.]
8|sur le territoire ancestral et non cédé du peuple mi’kmaq.
12-16|Je tiens aussi à saluer les générations de personnes noires dont le travail, la résistance, les familles et les communautés ont contribué à façonner cette province, même lorsque leurs contributions ont été délibérément exclues de notre histoire.
20|deux peuples distincts, deux luttes distinctes et deux identités distinctes.
23-25|Que se passe-t-il lorsqu’une personne dont les ancêtres sont arrivés avec les migrations des loyalistes noirs possède aussi une ascendance autochtone?
26-30|Que se passe-t-il lorsque les noms de famille, les communautés, les terres et les histoires transmises de génération en génération se recoupent? Et qui a décidé, au départ, que nos histoires devaient être séparées?
43|Pardon, mais elles ne sont pas toujours séparées.
50|Je m’appelle Tonya Paris, aussi connue comme [nom incertain] the Artist.
51-53|Je suis une Néo-Écossaise noire. Je suis aussi crie et mi’kmaw. Je suis artiste interdisciplinaire, conteuse, cinéaste et militante
55|Mes racines sont à Foundry Hill, en Nouvelle-Écosse.
59-62|Ma mère vient de Wabasca, en Alberta. Nous sommes donc des Cris de Bigstone. Elle est aussi mi’kmaw, de Pictou Landing. Nous sommes donc également mi’kmaw.
68|Et, comme l’a dit Wendi, il y en avait davantage. C’est une histoire inscrite dans le territoire.
74-77|La Nouvelle-Écosse reconnaît 52 communautés noires représentant des générations d’établissement, de survie, de développement communautaire et de continuité culturelle.
83-86|De North Preston, East Preston, Cherry Brook, Hammonds Plains et Beechville à Lucasville, Truro, Shelburne, Bridgetown, au comté de Guysborough et aux communautés du Cap-Breton, l’histoire noire de la Nouvelle-Écosse s’étend à toute la province.
99-101|Je ne suis pas apparentée à Wendi, mais nous avons des proches en commun. Je ne suis pas apparentée à Kim, mais nous avons aussi des proches en commun.
135-136|Et si je dis « autochtone », c’est parce que les Mi’kmaq ne sont pas le seul peuple autochtone en Nouvelle-Écosse.
139-142|On n’entend parler que des Mi’kmaq, mais les Malécites sont aussi très présents ici, ainsi que [nom incertain]. Et [nom incertain], on les voit surtout maintenant au Nouveau-Brunswick. Ils ont été repoussés.
146-152|Si une femme venait de la réserve de [nom incertain], de la nation mohawk, et qu’elle venait ici épouser un homme mi’kmaw, elle était alors considérée comme mi’kmaw. Elle perdait donc son appartenance à sa tribu pour faire partie de cette autre tribu. Mais techniquement, elle n’avait pas l’ascendance du peuple mi’kmaq.
157-158|Je n’ai jamais été trop autochtone pour être noire, mais je suis toujours trop noire pour être autochtone.
166|Ils diront que c’est pareil, n’est-ce pas?
168|Mais ce n’est pas le cas.
170-171|Le frère de ma grand-mère a été chef à [nom du lac incertain], en Alberta, pendant 48 ans.
174|Il m’a dit : « Pas étonnant que tu te croies seulement noire. »
178-184|Puis j’ai commencé à regarder. Et une chose que nous savons ici, c’est que la Nouvelle-Écosse a été colonisée la première, point final. Avant l’Amérique. Ils ont utilisé le chef Membertou, qui était un homme métis, pas un homme mi’kmaw : un homme métis. Il était métis.
197-199|Matthew DeCosta a été enterré à [lieu incertain]. Pourquoi? Pourquoi serait-il enterré à [lieu incertain] s’il n’était pas d’ici, ou s’il n’avait aucun lien ni aucune attache ici?
215-217|J’ai rencontré Eddy parce que je suis arrivée comme artiste en résidence à NSCAD, à l’Institute for the Study of Canadian Slavery.
223-225|Ce que nous avons découvert, c’est que la Loi sur les Indiens et le Negro Act sont les deux seules lois visant des peuples en Amérique du Nord.
228-229|Pourquoi adopter une loi pour des gens que vous avez fait venir de l’extérieur de votre pays?
233-237|La plupart des gens de nos communautés ici, en Nouvelle-Écosse, ont reçu beaucoup de terres. Beaucoup de terres n’étaient données qu’aux Autochtones : qu’on soit loyaliste noir ou autre, il y avait un lien avec l’autochtonie. C’est pourquoi aucun titre de propriété n’a été remis.
246|Mais c’est tout le système. C’est systémique.
254-255|Kim est arrivée un peu plus tard, mais j’utilise un terme identitaire différent de ces deux dames, n’est-ce pas?
258-265|Je me définis comme une Indienne noire, parce que ma mère est autochtone et mon père est noir. Ma mère vient de la réserve. J’ai le statut d’Indienne : je peux donc faire des choses pour les communautés noires que d’autres ne peuvent pas forcément faire, qu’il s’agisse de posséder des terres ou d’obtenir des terres de la Couronne pour certains projets au titre de l’autochtonie.
266-268|J’ai obtenu ma certification de dresseuse de chevaux en mai. Je souhaite maintenant créer une ferme équestre pour faire sortir nos enfants noirs et autochtones de leurs communautés et les accueillir là-bas.
280-289|La plupart des réserves, la plupart des Mi’kmaq ont combattu aux côtés des Français. Quand les Britanniques sont arrivés, ils ont combattu aux côtés des Noirs et des Malécites. Vous verrez donc les Noirs le long du littoral, parce que les Britanniques ont gagné, bien sûr. Vous nous verrez le long des côtes. Et les autres ont été repoussés vers l’intérieur des terres.
297-303|Tout ce territoire était le Mi’kma’ki. Oui. Le peuple mi’kmaq avait établi des communautés, un gouvernement, une gouvernance, des traditions spirituelles, des systèmes de parenté, des réseaux commerciaux et des responsabilités envers la terre et les eaux depuis des milliers d’années. Mais il en va de même pour les communautés noires.
307-310|Lorsque des personnes d’ascendance africaine sont arrivées en Nouvelle-Écosse par l’esclavage, le service militaire, la migration et le déplacement,
321-324|Le système colonial cherchait à contrôler la terre, le travail, les déplacements, l’identité et l’appartenance. Les communautés autochtones ont subi des violations des traités, la dépossession de leurs terres, des restrictions dans les réserves et des politiques d’assimilation.
325-335|Les communautés noires ont connu l’esclavage, la ségrégation, la discrimination dans les pratiques foncières, des inégalités en éducation et l’exclusion systémique. Dans la communauté noire, nous pouvions nous déplacer plus librement, malgré le racisme omniprésent. Les Mi’kmaq ne pouvaient pas quitter la réserve sans un bout de papier, tout comme les personnes réduites en esclavage ne pouvaient pas quitter une plantation sans ce bout de papier, n’est-ce pas?
349-351|des familles noires fondatrices de la Nouvelle-Écosse sont également autochtones. Pour la plupart, il suffit de remonter à nos grands-parents, non?
355-356|c’est que la plupart des Autochtones ont aussi un grand-parent noir.
361-362|Presque chacun d’entre nous peut retracer ses origines à Guysborough et à Tracadie.
364-367|Pour ma famille, je crois que c’est en 1845 que nous remontons à Tracadie et au comté de Guysborough. Ensuite, ils ont déménagé à Truro et ont fondé une autre communauté noire, à Foundry Hill. Tout est parti de là.
374-375|On trouve aussi des membres de la famille Paris à Africville, à Windsor et au Cap-Breton.
386|Si je dis : « Je suis Tonya Paris », on me demande : « Avec un R ou deux R? »
398-399|Parce que Gibson Woods ne serait pas au numéro 18 : Weymouth Falls est moins ancien que Gibson Woods.
411-412|Même lorsqu’aucun document officiel ne permet d’en confirmer tous les détails.
428-432|Mes grands-parents, mes arrière-grands-parents plutôt, sont inscrits comme « Indiens », mais la moitié de leurs enfants sont inscrits comme « Negro », et les autres comme « Indiens ». Comment deux personnes « indiennes » ont-elles eu un enfant classé « Negro »?
444-448|Ce n’est pas la communauté noire, mais la communauté autochtone qui m’a dit que je devais choisir. C’est comme me demander d’aimer soit ma mère, soit mon père. La communauté noire a toujours été accueillante et m’a toujours acceptée comme une personne à part entière.
454|Je suis Taureau, et on ne fait pas ça.
476-479|Je suis intervenante de proximité à la YWCA, et je travaille avec les refuges sécurisés. Ma mère accompagne des personnes aux prises avec la toxicomanie et des survivantes de la traite des personnes.
482-491|Parce que nous sommes sur le terrain, impliqués dans la communauté, les deux communautés nous voient alors pour ce que nous sommes. Par exemple, j’ai fait quelque chose mercredi dernier pour mon programme [nom incertain] à Diamond Bailey. C’est une maison de transition autochtone. Là-bas, on me voit comme autochtone. Mais quand je rentre chez moi, je suis simplement la fille de Big David. On me voit comme noire, sans me remettre en question. Ils savent que ma mère est autochtone, mais ça ne dérange personne.
508-509|L’enfant hérite donc d’une identité noire ou mi’kmaw, tandis que l’autre part de son ascendance n’est pas reconnue.
522|Ma grand-mère est décédée il y a deux ans. Elle avait 94 ans.
526-528|Je trouve que la jeune génération, pour une raison ou une autre, ne semble pas avoir cette même stabilité ni la possibilité d’avoir ces conversations. Je les ai avec mes fils, car je trouve cela important.
536-538|Elle a fréquenté le pensionnat de [nom incertain] de 5 à 14 ans. Il était donc très important pour elle de nous transmettre notre identité, de nous apprendre qui nous sommes.
540|Quand je parle de Foundry Hill à Truro et de North Preston, je ne parle pas de
548|Truro est plus qu’une ville sur une carte.
553-554|Pour moi, ces liens soulèvent des questions qui méritent une attention historique plus sérieuse.
557-559|Combien de liens familiaux ont été oubliés parce qu’un côté de l’histoire ancestrale a été documenté, mais pas l’autre?
566-569|Elle s’appelle Michelle et elle a été élevée entièrement comme [passage incertain]. L’année dernière, elle a découvert que cette femme à la peau foncée qu’elle pensait être sa grand-mère venait de Guysborough. C’est une Johnson, et elle est noire.
577-580|J’entends constamment dire : « Les Indiens noirs, ça n’existe pas. » Eh bien, sans doute, sauf que je suis là… Et on me demande : « Pourquoi dire que tu es noire avant d’être indienne? »
587|[nom de l’exposition incertain].
599-601|Nos institutions, nos écoles, nos communautés. La plupart des gens ignorent que nous avons encore ce que le Sud appelle des « sundown towns », des villes d’exclusion raciale, où l’on trouve des cordes de pendaison.
616-617|Encore une fois, je suis Taureau, donc on ne fait pas ça, n’est-ce pas?
619-620|Présente tes excuses aussi publiquement que tu as exprimé ton [mot incertain] envers moi.
622-624|Combien de ces liens restent cachés parce que nos institutions ont traditionnellement étudié ces populations séparément?
630-631|dans les régions de [lieu incertain], ainsi que dans toute la municipalité régionale d’Halifax. D’autres recherches historiques et architecturales…
638-640|à en parler il y a environ 20 ans, on me prenait pour une folle. On me disait que tout cela ne pouvait pas être vrai et qu’il n’y avait pas de croisement.
648|Et nous sommes quand même tous considérés comme des Néo-Écossais noirs, non?
663-669|Un autre lien important entre nos histoires et celles des communautés de Nouvelle-Écosse, c’est la terre. Pour les Mi’kmaq, elle est indissociable de leur souveraineté, des relations découlant des traités, de leur identité, de leurs pratiques culturelles et des responsabilités transmises de génération en génération. Pour les communautés noires historiques,
676-678|Les loyalistes noirs s’étaient vu promettre des terres et la liberté, mais beaucoup ont reçu des terres de moindre qualité, subi de longs retards ou n’en ont reçu aucune.
689-691|c’étaient des maisons semi-enterrées. Ces maisons renvoient aux anciennes façons dont les peuples autochtones construisaient leurs habitations.
701|de les recouvrir de peaux que de bâtir une maison longue ou un wigwam.
704-710|Ma grand-mère est crie. Les Cris sont connus pour leurs tipis. Elle n’a jamais vécu dans un tipi. Elle est née en 1929, donc elle en aurait habité un si c’était leur façon de vivre. Mais ce n’était pas le cas. Encore une fois, nous avons notre histoire racontée par les Blancs, et notre histoire racontée par nous-mêmes.
736-737|Ma grand-mère parlait des [mot incertain] qu’ils avaient. Mais là n’est pas la question.
738-740|Lorsque les habitants ont été déplacés et les bâtiments démolis dans les années 1960, la perte n’était pas seulement matérielle.
745|et des États-Unis, mais ce n’est pas pareil. Ce n’est pas pareil.
747-751|Il s’est passé trop de choses pour que tout puisse redevenir comme avant, même si on leur rendait les terres. Ce ne sera plus jamais pareil. Trop d’effacement de l’histoire, trop de souffrance et trop de pertes imposées à ces familles, qui se sont retrouvées en difficulté.
766-771|Ce n’est pas qu’elles ont disparu : on ne les considère plus comme des communautés distinctes. On les intègre à une autre communauté. C’est ce qu’on a fait avec Westphal. On a étendu Westphal jusqu’aux secteurs de Preston. Westphal ne s’étendait pas aussi loin.
778|C’était une seule grande réserve, qui faisait partie des cantons de Preston.
794-800|Ces familles ont été déplacées à Eskasoni et à Shubenacadie. Si vous regardez Eskasoni, Shubie et les noms de famille de ces gens, ce sont les mêmes qu’à East Preston, North Preston, Cherry Brook et Lake Loon : Johnson, Bernard, Brooks, Julian, [nom incertain] et Downey. Mais ils l’écrivent avec un I plutôt qu’un Y. Kelsey avec un Y plutôt qu’un I.
805-812|Encore une fois, même mon nom, Paris, avec deux R ou un R, n’est-ce pas? À l’origine, la famille noire l’écrivait avec deux R. Pour une raison ou une autre, un frère s’est fâché contre l’autre et a retiré un R du nom, parce qu’il ne voulait plus être associé à eux. On a maintenant toute une branche familiale avec un seul R, mais il s’agit de la même famille.
813-815|Dans notre famille, on trouve des personnes à la peau claire, aux cheveux roux et aux yeux verts, comme des personnes à la peau très foncée et aux cheveux très noirs.
820|Tout le monde demande : « Comment as-tu eu un fils à la peau claire? »
832-833|Parfois, il commence simplement quand on cesse de reconnaître les gens pour ce qu’ils sont.
837-838|Avant de mourir, il m’a dit qu’il était né « Indien » et allait mourir « Negro », et qu’il fallait corriger cela.
842|Elle nous disait pourtant tous les jours qu’elle était [mot incertain].
849-851|c’est parce qu’elles pratiquaient la médecine holistique. Et comme elles ne faisaient pas vivre l’industrie pharmaceutique à l’époque, on les traitait de sorcières.
855-859|Elles finiraient donc par cesser leurs activités et ne plus fabriquer leurs teintures et leurs autres remèdes. Mais il y a un groupe parmi nous… [nom incertain] s’est replongée dans cette histoire et a recommencé à fabriquer les teintures et le reste, à partir du livre de sa grand-mère.
867-870|Je veux revenir au nombre 52, car il a une importance particulière aujourd’hui. La reconnaissance des 52 communautés noires historiques par la Nouvelle-Écosse compte.
873-879|Elles en sont un élément fondateur. Mais je nous invite à voir au-delà de ces panneaux. Un panneau peut indiquer où une communauté a existé. Il ne peut pas, à lui seul, tout nous dire des personnes qui y vivaient. Nous avons beaucoup de panneaux, mais nous devons avoir ces conversations. Nous étions à Tracadie il y a quelques mois pour en parler,
895|Les Autochtones sont très, très attachés aux protocoles.
904-909|Une peinture peut vous amener à remettre en question ce qu’on nous a appris. Une photographie peut préserver un visage longtemps après qu’un nom a disparu des registres publics. Une installation peut rendre visible l’absence d’une communauté.
921-924|Que se passe-t-il quand il devient une conversation, une trace, une question, une forme de résistance ou une occasion pour quelqu’un de reconnaître sa propre histoire?
937|J’ai 54 ans, et je me souviens de l’époque où l’histoire des Noirs n’avait pas un mois.
963|Aujourd’hui, ils diront que ce fonds n’a jamais existé.
967|Mais la communauté autochtone recevait aussi ces fonds.
977-981|Beaucoup de personnes à la peau brune, ou de femmes autochtones qui épousaient des personnes à la peau brune, relevaient du Negro Act, plus restrictif encore que la Loi sur les Indiens, qui est déjà très restrictive.
985-987|Certains d’entre nous ont une ascendance majoritairement autochtone. D’autres avaient aussi cette ascendance, puis ont été reclassés.
990|Et bien sûr, Jesse va se fâcher : nous allons conclure.
991-996|Je vais donc conclure en disant que, dans certaines de nos familles, ces histoires ne sont pas simplement liées. Elles sont inséparables. Les rivières peuvent prendre leur source à différents endroits, mais là où elles se rencontrent, elles font partie d’une histoire plus vaste.
998|Nous allons donc nous arrêter là. [Passage incertain.]
'''

out = Path('corrected')
out.mkdir(exist_ok=True)
for source,target,sha,data,count in [('tonya.srt','tonya-en.srt','809e447f0bddd1d402dd39833578379aa422807b',EN,902),('tonya-fr.srt','tonya-fr.srt','645c0337b699973cf1a11e58d22fc62630ad5eec',FR,999)]:
    cues = load(source,sha)
    times = [c[1] for c in cues]
    assert len(cues) == count
    patch(cues,data)
    for i,c in enumerate(cues,1):
        text = ' '.join(c[2:])
        for a,b in [('Founders Hill','Foundry Hill'),('Wendy','Wendi'),('Tanya Paris','Tonya Paris'),('Tanya Pierce','Tonya Paris'),('Westfall','Westphal')]:
            text = text.replace(a,b)
        if source == 'tonya.srt':
            text = re.sub(r'\bblack\b','Black',text)
            text = re.sub(r'\bindigenous\b','Indigenous',text)
        else:
            for a,b in [('indigènes','autochtones'),('indigène','autochtone'),('au lycée','à l’école secondaire'),('le lycée','l’école secondaire'),('loi indienne','Loi sur les Indiens'),('loi sur les Indiens','Loi sur les Indiens'),('loi sur les Noirs','Negro Act')]:
                text = text.replace(a,b)
        c[2:] = textwrap.wrap(text,46,break_long_words=False,break_on_hyphens=False)
        assert c[0] == str(i) and c[1] == times[i-1] and text.strip()
        assert re.fullmatch(r'\d{2}:\d{2}:\d{2},\d{3} --> \d{2}:\d{2}:\d{2},\d{3}',c[1])
    (out/target).write_text('\n\n'.join('\n'.join(c) for c in cues)+'\n',encoding='utf-8-sig')
