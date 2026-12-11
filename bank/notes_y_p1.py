"""In-depth notes, Paper 1: social influence, memory, attachment, psychopathology.
Each topic: detailed AO1, elaborated AO3 points (point, evidence, explain, link) and a 16-mark plan."""
from gen.model import Note


def P(topic, ao1, ao3, plan=None, keys=(), mistakes=()):
    secs = [("In depth: what to describe (AO1)", ao1), ("In depth: evaluation built out fully (AO3)", ao3)]
    if plan:
        secs.append(("16-mark plan: " + plan[0], plan[1]))
    return Note(topic, secs, keys=list(keys), mistakes=list(mistakes))


NOTES = [
    P("conformity", [
        "Types (Kelman): compliance (public but not private change, temporary), identification (public and private change while part of a valued group), internalisation (deep, permanent private and public change).",
        "Explanations (Deutsch and Gerard): normative social influence – the need to be liked; leads to compliance; stronger with friends or strangers when concerned about rejection. Informational social influence – the need to be right; leads to internalisation; stronger when the situation is ambiguous or others are experts.",
        "Asch (1951): 123 American male students judged line lengths with confederates who gave wrong answers on 12 of 18 critical trials; 36.8% conformity overall, 75% conformed at least once, 25% never.",
        "Variables: group size (conformity rose to 3 confederates then levelled off), unanimity (a dissenter reduced conformity to about 5.5%), task difficulty (harder lines increased conformity – ISI).",
        "Social roles: Zimbardo's Stanford Prison Experiment (1973) – 24 male students randomly assigned to guard or prisoner; guards became brutal, prisoners passive; study ended after 6 days instead of 14.",
    ], [
        "Asch's study lacks temporal validity: Perrin and Spencer (1980) found only one conformity in 396 trials with engineering students, suggesting the results reflect the conformist 1950s US, so they may not generalise to today.",
        "Artificial task: judging lines has no consequences, so demand characteristics may explain conformity; real-world conformity may be higher or lower.",
        "Support for ISI: Lucas et al (2006) found more conformity to wrong answers on harder maths problems, showing ambiguity increases informational influence.",
        "Zimbardo: lacked control of researcher bias (Zimbardo was superintendent); Banuazizi and Movahedi (1975) argued participants were play-acting stereotypes; only a third of guards were brutal, so dispositional factors matter too. Ethical issues: psychological harm, the right to withdraw was undermined.",
        "Reicher and Haslam's BBC prison study (2006) found guards did not identify with their role, supporting social identity theory over automatic role conformity.",
    ], ("Discuss research into conformity", [
        "AO1 (6 marks): define types and explanations; describe Asch's procedure, findings and variables; briefly Zimbardo.",
        "AO3 (10 marks): three or four developed points – temporal validity, artificial task and demand characteristics, cultural differences (Smith and Bond: more conformity in collectivist cultures), Zimbardo's methodological and ethical issues.",
        "Mark-scheme tip: 'Discuss' needs AO1 and AO3; top band needs 'effective' evaluation – each point explained and linked to what it means for the theory.",
    ]), [("Internalisation", "private and public acceptance of group norms"), ("ISI", "conforming because others are believed to be right")],
       ["Writing a list of evaluation points without explaining their implications."]),
    P("obedience", [
        "Milgram (1963): 40 American men in a 'learning' study gave shocks from 15V to 450V to a confederate; 65% went to 450V; 100% to 300V. Prods such as 'the experiment requires you to continue'. Many showed signs of extreme stress.",
        "Situational variables: proximity (teacher and learner in same room: 40%; touch-proximity: 30%), location (run-down office block: 47.5%), uniform (experimenter replaced by 'member of the public': 20%).",
        "Situational explanations: agentic state (acting as an agent of authority, feeling no personal responsibility) versus autonomous state; agentic shift; binding factors; legitimacy of authority (hierarchical structure).",
        "Dispositional explanation: the authoritarian personality (Adorno et al, 1950) measured on the F-scale; rooted in a strict upbringing, displaced hostility, rigid thinking.",
    ], [
        "Support for agentic state: Blass and Schmitt (1997) found students blamed the experimenter more than the participant for harm.",
        "Legitimacy explains cultural differences: Kilham and Mann (1974) found 16% obedience in Australian women; Mantell (1971) 85% in Germany.",
        "Milgram's research lacks internal validity: Perry (2013) found many participants believed the shocks were fake.",
        "Authoritarian personality limitations: correlation not causation; cannot explain obedience in whole societies (Nazi Germany).",
        "Ethical issues: deception, stress; but 84% said they were glad to have participated.",
    ], ("Discuss explanations of obedience", [
        "AO1: describe agentic state, legitimacy and the authoritarian personality.",
        "AO3: evaluate each explanation with research evidence and limitations; compare situational with dispositional approaches.",
    ]), [("Agentic state", "acting on behalf of authority"), ("F-scale", "a measure of authoritarian personality")],
       ["Describing Milgram's study when the question asks for explanations."]),
    P("resistance", [
        "Social support: a dissenter breaks unanimity; in Milgram's variations, a disobedient peer reduced obedience to 10%.",
        "Locus of control (Rotter): internals believe they control their behaviour; externals believe fate or others control it. Internals are more likely to resist.",
    ], [
        "Support: Gamson et al (1982) found 29 of 33 groups rebelled when in groups.",
        "Locus of control: Holland (1967) found internals more likely to resist in Milgram-type studies; but Twenge et al (2004) found people becoming more external yet more resistant, suggesting other factors.",
    ], None, [("Locus of control", "perceived control over life events")], ["Not linking evaluation to resistance specifically."]),
    P("minority-influence", [
        "Moscovici (1969): a consistent minority of 2 confederates called blue slides green; 8.42% of answers green compared with 1.25% when inconsistent.",
        "Consistency, commitment (augmentation principle), flexibility (Nemeth). Snowball effect and social cryptomnesia explain social change.",
        "Social change process: drawing attention, consistency, deeper processing, augmentation, snowball effect, social cryptomnesia. Examples: suffragettes, civil rights movement.",
    ], [
        "Support: Wood et al (1994) meta-analysis found consistent minorities more influential.",
        "Limitation: artificial tasks; real minorities face hostility; change is slow.",
        "Nolan et al (2008) found that information about others' energy use reduced consumption, showing normative influence in social change.",
    ], None, [("Social cryptomnesia", "people forget where a change came from")], ["Mixing up minority influence and obedience."]),
    P("msm", [
        "Atkinson and Shiffrin (1968): sensory register (iconic and echoic; huge capacity, under half a second); short-term memory (about 7 ± 2 items – Miller; 18–30 seconds – Peterson and Peterson; acoustic coding – Baddeley); long-term memory (unlimited, potentially lifetime – Bahrick; semantic coding).",
        "Types of LTM (Tulving): episodic (personal experiences, time-stamped), semantic (facts), procedural (skills, unconscious).",
    ], [
        "Support: clinical case of HM – damage to the hippocampus left STM intact but stopped new LTM formation.",
        "Limitation: KF had impaired STM for verbal but not visual information, showing STM is not unitary – supports the working memory model.",
        "Limitation: maintenance rehearsal is not the only route to LTM (Craik and Watkins elaborative rehearsal).",
    ], ("Discuss the multi-store model of memory", [
        "AO1: describe stores, capacity, duration and coding; rehearsal.",
        "AO3: support (HM, Baddeley's coding study), limitations (KF, oversimplified, artificial stimuli).",
    ]), [("Episodic memory", "memory of personal events")], ["Saying STM capacity is exactly 7."]),
    P("wmm", [
        "Baddeley and Hitch (1974): central executive (allocates attention), phonological loop (articulatory process and phonological store), visuo-spatial sketchpad (visual cache and inner scribe), episodic buffer (added 2000; links information).",
    ], [
        "Support: dual-task studies show people can do a visual and a verbal task together but not two verbal tasks.",
        "Support: KF's selective deficit.",
        "Limitation: the central executive is vague.",
    ], None, [("Central executive", "controls attention in the WMM")], ["Forgetting the episodic buffer."]),
    P("forgetting", [
        "Interference: proactive (old interferes with new) and retroactive (new interferes with old). McGeoch and McDonald (1931) found similar material produced most interference.",
        "Retrieval failure due to absence of cues: encoding specificity principle (Tulving). Context-dependent (Godden and Baddeley 1975 – divers recalled more when learning and recall environments matched) and state-dependent forgetting (Carter and Cassaday 1998 – antihistamines).",
    ], [
        "Interference: artificial lab tasks; Baddeley and Hitch (1977) rugby players' recall of teams shows real-world interference.",
        "Retrieval failure: strong evidence, but context effects are weak in everyday life; Baddeley says contexts must be very different.",
    ], None, [("Encoding specificity", "cues present at encoding aid retrieval")], ["Confusing proactive and retroactive interference."]),
    P("eyewitness", [
        "Misleading information: Loftus and Palmer (1974) – verb 'smashed' gave higher speed estimates (40.5 mph) than 'contacted' (31.8); more saw broken glass. Post-event discussion: Gabbert et al (2003) – 71% reported information from a co-witness.",
        "Anxiety: Johnson and Scott (1976) weapon focus reduced identification; Yuille and Cutshall (1986) real witnesses had accurate recall.",
        "Cognitive interview (Fisher and Geiselman): report everything, reinstate context, reverse order, change perspective. Enhanced cognitive interview adds rapport.",
    ], [
        "Misleading info: lab studies lack real-world consequences (Foster et al).",
        "Anxiety: inconsistent research; the Yerkes–Dodson law may explain.",
        "Cognitive interview: Köhnken et al (1999) found 41% more correct information but also more incorrect information.",
    ], None, [("Weapon focus", "attention drawn to the weapon reduces memory for the face")], ["Not distinguishing lab and field research."]),
    P("caregiver-infant", [
        "Reciprocity and interactional synchrony (Meltzoff and Moore 1977: infants imitated adult gestures at 2–3 weeks).",
        "Schaffer and Emerson (1964): 60 Glasgow babies; stages – asocial, indiscriminate, specific (7 months), multiple attachments. 65% of first attachments to the mother.",
        "Role of the father: Grossmann (2002) – fathers' play quality linked to adolescent attachment; Field (1978) – primary caregiver fathers behave like mothers.",
    ], [
        "Hard to know infant intentions; Schaffer and Emerson's mothers' reports may be biased; sample from one culture and era.",
    ], None, [("Interactional synchrony", "caregiver and infant mirror each other's actions")], ["Mixing up reciprocity and synchrony."]),
    P("attachment-explanations", [
        "Animal studies: Lorenz (1935) imprinting in geese; Harlow (1958) rhesus monkeys preferred cloth mother over wire mother with milk – contact comfort matters more than food.",
        "Learning theory: classical conditioning (mother associated with food) and operant conditioning (drive reduction). Bowlby's monotropic theory: innate, critical period (around 2.5 years), monotropy, social releasers, internal working model.",
    ], [
        "Learning theory is contradicted by Harlow and Schaffer and Emerson (feeding not the key).",
        "Bowlby: support from Brazelton et al; limitation – Schaffer and Emerson's multiple attachments; critical period better seen as a sensitive period.",
    ], None, [("Monotropy", "one special attachment figure"), ("Internal working model", "mental template for future relationships")], ["Ignoring the ethics of Harlow's research."]),
    P("strange-situation", [
        "Ainsworth (1970): eight episodes measuring proximity seeking, exploration, stranger anxiety, separation anxiety and reunion behaviour.",
        "Types: secure (66%), insecure-avoidant (22%), insecure-resistant (12%).",
        "Van IJzendoorn and Kroonenberg (1988): 32 studies, 8 countries; secure most common; avoidant highest in Germany; resistant highest in Israel and Japan; more variation within than between countries.",
    ], [
        "High inter-rater reliability; but culture-bound (Takahashi 1990: Japanese infants highly distressed because separation rarely occurs).",
    ], None, [("Imposed etic", "using one culture's measure in another")], ["Assuming secure attachment rates are the same worldwide."]),
    P("deprivation", [
        "Bowlby's maternal deprivation theory: separation in the critical period causes lasting emotional and intellectual harm. 44 thieves study (1944): 14 affectionless psychopaths, 12 had prolonged separation.",
        "Romanian orphan studies: Rutter's ERA study – adopted before 6 months recovered; after 6 months disinhibited attachment and lower IQ. Zeanah et al (2005) Bucharest Early Intervention Project.",
    ], [
        "44 thieves: correlational, researcher bias; Lewis (1954) replicated with 500 young people and found no link.",
        "Orphan studies: valuable real-world application to adoption practice; but confounding variables and long-term effects still unknown.",
    ], None, [("Disinhibited attachment", "equally friendly to strangers and familiar people")], ["Confusing deprivation with privation."]),
    P("later-relationships", [
        "Internal working model (Bowlby): early attachment forms a template for later relationships.",
        "Hazan and Shaver (1987) 'love quiz': secure adults had long-lasting relationships; avoidant ones feared intimacy.",
        "Also friendships (Kerns), parenting (Bailey et al 2007 – intergenerational continuity).",
    ], [
        "Retrospective data; correlation not causation; temperament may explain both early and later behaviour.",
    ], None, [("Continuity hypothesis", "early attachment predicts later relationships")], ["Writing deterministic conclusions."]),
    P("abnormality", [
        "Statistical infrequency, deviation from social norms, failure to function adequately (Rosenhan and Seligman's signs), deviation from ideal mental health (Jahoda's criteria).",
    ], [
        "Each definition has strengths and limitations: statistical infrequency ignores desirable rarity; social norms vary by culture and time; failure to function is subjective; ideal mental health is too demanding.",
    ], None, [("Jahoda's criteria", "positive features of mental health")], ["Missing limitations for each definition."]),
    P("phobias", [
        "Characteristics: behavioural (panic, avoidance), emotional (anxiety), cognitive (irrational beliefs, selective attention).",
        "Two-process model (Mowrer): classical conditioning acquires the phobia; operant conditioning maintains it through avoidance (negative reinforcement). Little Albert (Watson and Rayner 1920).",
        "Treatments: systematic desensitisation (relaxation, hierarchy, counterconditioning) and flooding (immediate exposure, extinction).",
    ], [
        "Two-process: ignores cognitive factors and evolutionary preparedness (Seligman).",
        "SD: Gilroy et al (2003) found SD effective; suitable for many. Flooding: quick but traumatic.",
    ], None, [("Negative reinforcement", "avoiding an unpleasant stimulus strengthens behaviour")], ["Confusing SD with flooding."]),
    P("depression", [
        "Characteristics: behavioural (activity changes), emotional (sadness, anger), cognitive (negative schemas).",
        "Beck's negative triad and Ellis's ABC model.",
        "CBT: cognitive restructuring, behavioural activation. Ellis's REBT: disputing irrational beliefs.",
    ], [
        "Beck: support from Grazioli and Terry (2000); CBT effective (March et al 2007); but ignores biological factors.",
    ], None, [("Negative triad", "negative views of self, world and future")], ["Using a 'cure' claim for CBT."]),
    P("ocd", [
        "Characteristics: compulsions, obsessions, anxiety.",
        "Genetic explanations (candidate genes, polygenic), neural explanations (serotonin, orbitofrontal cortex).",
        "Drug therapy: SSRIs increase serotonin.",
    ], [
        "Genetic: twin studies show concordance but not 100%.",
        "SSRIs: effective but side effects and relapse.",
    ], None, [("SSRI", "drugs that increase serotonin levels")], ["Saying genes alone cause OCD."]),
]
