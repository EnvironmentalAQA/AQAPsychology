"""Fuller revision notes for 7182 Paper 1 (social influence, memory, attachment, psychopathology), aimed at exam answers.

build.py merges these after the notes in notes_p1p2.py.  'How to word it for the marks' follows AQA
mark schemes: accurate AO1 with named researchers and findings, AO2 application that quotes the
scenario, and AO3 evaluation that is explained and linked back to the question (not generic critique).
"""
from gen.model import Note

W = "How to word it for the marks"
K = "Key research"
E = "Evaluation points (AO3)"

NOTES = [
    Note("conformity", [
        (K, [
            "<b>Asch (1951)</b>: 123 male US students judged line lengths with confederates who gave wrong answers on 12 of 18 critical trials; conformity on 36.8% of critical trials; 25% never conformed; 75% conformed at least once.",
            "Variables: <b>group size</b> (conformity rose to about 31.8% with three confederates, little increase beyond), <b>unanimity</b> (fell to about 5.5% with a dissenter), <b>task difficulty</b> (more conformity when lines were similar – ISI).",
            "<b>Types</b>: compliance (public, not private), identification (public and private while in the group), internalisation (genuine, permanent change).",
            "<b>Explanations</b> (Deutsch and Gerard 1955): <b>normative social influence</b> (desire to be liked, fear of rejection) and <b>informational social influence</b> (desire to be right, ambiguous situations).",
            "<b>Zimbardo (1973)</b> Stanford Prison Experiment: 21 male students randomly assigned to guards or prisoners; guards became abusive, prisoners passive; stopped after 6 days instead of 14 – conformity to <b>social roles</b>.",
        ]),
        (E, [
            "Asch: <b>lacks temporal validity</b> (Perrin and Spencer 1980 found almost no conformity among UK engineering students) – a 'child of its time' in 1950s America.",
            "Asch: artificial task with low stakes, so low <b>mundane realism</b>; findings may not generalise to real-world decisions.",
            "Support for ISI: Lucas et al. (2006) found more conformity on hard maths problems.",
            "Zimbardo: <b>demand characteristics</b> – Banuazizi and Movahedi (1975) found most students could guess the aim; guards may have been play-acting.",
            "Zimbardo: overstates the power of roles – only a third of guards behaved brutally; <b>dispositional</b> factors matter (Fromm).",
            "Ethics: lack of protection from harm; Zimbardo's dual role as researcher and superintendent.",
        ]),
        (W, [
            "Name the type precisely and explain it: 'internalisation – the person <b>privately accepts</b> the group's view, so the change persists when the group is absent'.",
            "In application questions, quote the scenario: 'Jo changes her answer only when others can hear her, which shows compliance due to NSI'.",
            "In AO3, explain <b>why</b> a criticism matters: 'because the sample was all American men, the results may not generalise to women or collectivist cultures'.",
        ]),
    ], keys=[("Normative social influence", "Conforming to be liked or accepted."), ("Informational social influence", "Conforming because you believe others are right."),
             ("Internalisation", "Deep conformity where the group's view is accepted publicly and privately.")],
       mistakes=["Giving generic evaluation ('it was unethical') without explaining the consequence for the conclusions.", "Mixing up compliance and identification."]),

    Note("obedience", [
        (K, [
            "<b>Milgram (1963)</b>: 40 male volunteers told to give increasing 'shocks' to a learner; 65% went to 450 V; all went to 300 V; signs of extreme stress.",
            "Situational variables: <b>proximity</b> (teacher and learner in the same room 40%; touch proximity 30%; experimenter by phone 20.5%), <b>location</b> (run-down office block 47.5%), <b>uniform</b> (ordinary person giving orders 20%).",
            "<b>Agentic state</b>: acting as an agent of authority, feeling no personal responsibility; <b>autonomous state</b>; <b>agentic shift</b>; <b>binding factors</b> keep people obeying.",
            "<b>Legitimacy of authority</b>: we accept the right of those higher in a hierarchy to give orders.",
            "<b>Authoritarian personality</b> (Adorno 1950): F-scale; harsh, conditional upbringing; respect for authority, hostility to inferiors.",
            "Bickman (1974): people obeyed a person in a guard's uniform more than one in a milkman's or ordinary clothes – field evidence for uniform.",
        ]),
        (E, [
            "Milgram: <b>internal validity</b> questioned – Perry (2013) found many participants suspected the shocks were fake; but Sheridan and King (1972) found 54% of men and 100% of women gave real shocks to a puppy.",
            "Situational explanations underplay personality: Elms and Milgram (1966) found fully obedient participants scored higher on the F-scale.",
            "Cross-cultural replications vary (Mantell 1971 – 85% in Germany; Kilham and Mann 1974 – 28% in Australia).",
            "Authoritarian personality: education level may explain the link (Hyman and Sheatsley 1954); cannot explain whole societies obeying (Nazi Germany).",
        ]),
        (W, [
            "If asked what situational variables tell us about <b>why</b> we obey, discuss the general conclusion (social context shapes behaviour, agentic state) – not just Milgram's ethics.",
            "Match explanations correctly: proximity ≠ legitimacy of authority.",
        ]),
    ], keys=[("Agentic state", "Acting on behalf of an authority, not taking personal responsibility."), ("Legitimacy of authority", "Accepting that people higher in a hierarchy have the right to give orders.")],
       mistakes=["Evaluating Milgram's ethics instead of answering the question set.", "Confusing the situational variables with the explanations."]),

    Note("resistance", [
        (K, [
            "<b>Social support</b>: a dissenter breaks unanimity (Asch: conformity fell to about 5.5%); disobedient peer in Milgram's variation reduced obedience to 10%.",
            "<b>Locus of control</b> (Rotter): internals take responsibility and are more likely to resist; externals believe events are outside their control.",
        ]),
        (E, [
            "Support: Gamson et al. (1982) – groups resisted an unjust authority (88% rebelled).",
            "Holland (1967): 37% of internals did not go to the highest shock vs 23% of externals; but Twenge et al. (2004) found people became more external but also more resistant over time – contradicting LOC.",
        ]),
        (W, [
            "Explain the mechanism: 'the dissenter acts as a model of resistance and reduces normative pressure'.",
        ]),
    ], keys=[("Locus of control", "The extent to which people believe they control events in their lives.")],
       mistakes=["Describing social support without linking it to reduced conformity or obedience."]),

    Note("minority-influence", [
        (K, [
            "<b>Moscovici (1969)</b>: blue/green slides; consistent minority got 8.42% green answers; inconsistent 1.25%.",
            "Key factors: <b>consistency</b> (synchronic and diachronic), <b>commitment</b> (augmentation principle), <b>flexibility</b> (Nemeth).",
            "Social change: drawing attention → consistency → deeper processing → augmentation → <b>snowball effect</b> → social cryptomnesia. Examples: suffragettes, civil rights.",
            "Majority influence also creates change through social norms interventions.",
        ]),
        (E, [
            "Support for deeper processing: Martin et al. (2003).",
            "Real-world social change is slow; artificial tasks limit generalisation.",
        ]),
        (W, [
            "Explain each step of social change with a real example.",
        ]),
    ], keys=[("Snowball effect", "Minority view spreads gradually until it becomes the majority."), ("Social cryptomnesia", "People forget where a change came from.")],
       mistakes=["Listing factors without explaining how they persuade."]),

    Note("msm", [
        (K, [
            "<b>Atkinson and Shiffrin (1968)</b>: sensory register → (attention) → STM → (rehearsal) → LTM; retrieval.",
            "Coding: STM acoustic, LTM semantic (Baddeley 1966). Capacity: STM 7±2 (Miller), LTM unlimited. Duration: STM about 18–30 s (Peterson and Peterson 1959), LTM up to a lifetime (Bahrick 1975).",
            "Types of LTM (Tulving): <b>episodic</b> (events, time-stamped), <b>semantic</b> (facts), <b>procedural</b> (skills, implicit).",
        ]),
        (E, [
            "Support: HM and Clive Wearing show separate stores.",
            "Too simple: KF had impaired STM for verbal but not visual information – STM is not a unitary store.",
            "Rehearsal is not always needed to transfer to LTM.",
        ]),
        (W, [
            "Describe each store with coding, capacity and duration.",
            "Apply to scenarios carefully: distinguish STM and LTM effects.",
        ]),
    ], keys=[("Coding", "Format in which information is stored."), ("Procedural memory", "Memory of how to do things.")],
       mistakes=["Confusing the multi-store model with the working memory model."]),

    Note("wmm", [
        (K, [
            "<b>Baddeley and Hitch (1974)</b>: <b>central executive</b> (attention, limited capacity), <b>phonological loop</b> (phonological store and articulatory process), <b>visuo-spatial sketchpad</b> (visual cache, inner scribe), <b>episodic buffer</b> (added 2000; integrates information).",
            "Dual-task studies: performance suffers when two tasks use the same component.",
        ]),
        (E, [
            "Support from KF and dual-task research.",
            "Central executive is vaguely defined.",
        ]),
        (W, [
            "In applied questions focus on the components the scenario uses (phonological loop vs sketchpad).",
            "Don't confuse the episodic buffer with episodic memory.",
        ]),
    ], keys=[("Central executive", "Directs attention to the slave systems.")],
       mistakes=["Confusing the episodic buffer with episodic memory."]),

    Note("forgetting", [
        (K, [
            "<b>Interference</b>: proactive (old interferes with new) and retroactive (new interferes with old); McGeoch and McDonald (1931).",
            "<b>Retrieval failure</b> due to absence of cues: context-dependent (Godden and Baddeley 1975 divers) and state-dependent (Carter and Cassaday 1998).",
        ]),
        (E, [
            "Interference: lab tasks are artificial.",
            "Retrieval failure: real-world support; context effects may be weaker in real life.",
        ]),
        (W, [
            "Name the type of interference correctly when applying it.",
        ]),
    ], keys=[("Proactive interference", "Older learning disrupts recall of newer learning.")],
       mistakes=["Swapping proactive and retroactive interference."]),

    Note("eyewitness", [
        (K, [
            "Misleading information: <b>leading questions</b> (Loftus and Palmer 1974: 'smashed' gave 40.5 mph vs 'contacted' 31.8 mph), post-event discussion (Gabbert et al. 2003).",
            "<b>Anxiety</b>: weapon focus (Johnson and Scott 1976) vs Yuille and Cutshall (1986) real witnesses accurate.",
            "<b>Cognitive interview</b> (Fisher and Geiselman): report everything, reinstate the context, reverse the order, change perspective; enhanced CI.",
        ]),
        (E, [
            "Lab studies lack real-life consequences.",
            "CI: time-consuming; Köhnken et al. (1999) found more correct and incorrect information.",
        ]),
        (W, [
            "Name each CI technique and explain why it helps recall.",
        ]),
    ], keys=[("Cognitive interview", "Police interview method to improve eyewitness recall.")],
       mistakes=["Describing CI techniques without explaining them."]),

    Note("caregiver-infant", [
        (K, [
            "<b>Reciprocity</b> and <b>interactional synchrony</b> (Meltzoff and Moore 1977).",
            "<b>Schaffer and Emerson (1964)</b>: stages – asocial, indiscriminate, specific, multiple attachments; 60 Glasgow babies.",
            "Role of the father: Grossmann (2002), Field (1978).",
        ]),
        (E, [
            "Difficult to test infant behaviour; intentionality hard to know.",
            "Schaffer and Emerson: good external validity; mothers' reports may be biased.",
        ]),
        (W, [
            "Describe each stage with ages.",
        ]),
    ], keys=[("Interactional synchrony", "Mother and infant mirror each other's actions.")],
       mistakes=["Confusing reciprocity with interactional synchrony."]),

    Note("attachment-explanations", [
        (K, [
            "<b>Lorenz (1935)</b>: imprinting in geese; critical period.",
            "<b>Harlow (1958)</b>: monkeys preferred a soft cloth mother to a wire mother with milk – contact comfort.",
            "<b>Learning theory</b>: classical and operant conditioning, cupboard love; Social Learning Theory.",
            "<b>Bowlby's monotropic theory</b>: innate, critical period, monotropy, internal working model, social releasers.",
        ]),
        (E, [
            "Link animal findings to human attachment explicitly.",
            "Learning theory challenged by Harlow.",
        ]),
        (W, [
            "Explain how animal studies inform human attachment theories.",
        ]),
    ], keys=[("Monotropy", "Special attachment to one caregiver."), ("Internal working model", "Mental template for future relationships.")],
       mistakes=["Evaluating Lorenz and Harlow without linking to human attachment."]),

    Note("strange-situation", [
        (K, [
            "<b>Ainsworth (1970)</b>: secure (66%), insecure-avoidant (22%), insecure-resistant (12%).",
            "<b>Van IJzendoorn and Kroonenberg (1988)</b>: cultural variations meta-analysis.",
        ]),
        (E, [
            "Strange Situation: good inter-rater reliability; culture bias.",
        ]),
        (W, [
            "Describe each type with behaviours.",
        ]),
    ], keys=[("Separation anxiety", "Distress when caregiver leaves.")],
       mistakes=["Misidentifying attachment types."]),

    Note("deprivation", [
        (K, [
            "<b>Bowlby's maternal deprivation</b>: 44 thieves study (1944).",
            "Romanian orphans: Rutter (2011), Zeanah (2005).",
        ]),
        (E, [
            "Bowlby: flawed evidence; deprivation vs privation.",
        ]),
        (W, [
            "Distinguish deprivation and privation.",
        ]),
    ], keys=[("Institutionalisation", "Effects of growing up in an institution.")],
       mistakes=["Confusing deprivation and privation."]),

    Note("later-relationships", [
        (K, [
            "Internal working model; Hazan and Shaver (1987) love quiz.",
        ]),
        (E, [
            "Correlational; retrospective.",
        ]),
        (W, [
            "Link early attachment types to adult relationships.",
        ]),
    ], keys=[("Continuity hypothesis", "Attachment type predicts later relationships.")],
       mistakes=["Treating correlation as causation."]),

    Note("abnormality", [
        (K, [
            "Definitions: statistical infrequency, deviation from social norms, failure to function adequately (Rosenhan and Seligman), deviation from ideal mental health (Jahoda).",
        ]),
        (E, [
            "Each definition has limits: e.g. statistical infrequency labels high IQ as abnormal.",
        ]),
        (W, [
            "Apply definitions to scenarios carefully.",
        ]),
    ], keys=[("Statistical infrequency", "Behaviour that is rare in the population.")],
       mistakes=["Confusing the definitions."]),

    Note("phobias", [
        (K, [
            "Characteristics: behavioural (avoidance, panic), emotional (anxiety, fear), cognitive (irrational beliefs, selective attention).",
            "<b>Two-process model</b> (Mowrer): classical conditioning acquires the phobia, operant conditioning maintains it (negative reinforcement from avoidance).",
            "Treatments: <b>systematic desensitisation</b> (anxiety hierarchy, relaxation, reciprocal inhibition) and <b>flooding</b>.",
        ]),
        (E, [
            "SD suits most phobias but is less suitable for social or free-floating phobias.",
        ]),
        (W, [
            "Apply both processes to a scenario.",
        ]),
    ], keys=[("Reciprocal inhibition", "Two opposing emotions cannot exist at the same time.")],
       mistakes=["Confusing which phobias SD suits."]),

    Note("depression", [
        (K, [
            "Characteristics: behavioural (activity levels), emotional (low mood), cognitive (negative thinking).",
            "<b>Beck's negative triad</b> and <b>Ellis's ABC model</b>.",
            "Treatments: <b>CBT</b>, Ellis's REBT.",
        ]),
        (E, [
            "CBT effective (March et al. 2007).",
        ]),
        (W, [
            "Develop each factor rather than listing.",
        ]),
    ], keys=[("Negative triad", "Negative views of self, world and future.")],
       mistakes=["Listing factors without development."]),

    Note("ocd", [
        (K, [
            "Characteristics: obsessions and compulsions.",
            "Genetic explanations: SERT gene, COMT gene.",
            "Neural explanations: low serotonin, worry circuit.",
            "Treatments: SSRIs.",
        ]),
        (E, [
            "Link SERT to SSRI effectiveness.",
        ]),
        (W, [
            "Explain how SSRIs work.",
        ]),
    ], keys=[("SSRI", "Selective serotonin reuptake inhibitor.")],
       mistakes=["Not linking SERT to SSRIs."]),
]
