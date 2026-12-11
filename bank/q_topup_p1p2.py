"""Top-up practice questions (added 2026-12-10): Papers 1 and 2 topics with the fewest questions."""
from gen.model import Q, P, T, lv

QUESTIONS = [
    # ================================================================== Social influence
    Q("SI-18", "resistance", title="Resistance in a scenario", parts=[
        P("Read the item and then answer the question that follows.<br>At a staff meeting, the manager tells everyone to sign a document saying a "
          "faulty product is safe. Asha refuses. Once she has spoken up, two colleagues also refuse. Asha says she always takes responsibility for what "
          "happens in her life.<br>Explain how social support and locus of control could account for the behaviour in the item.", 4,
          ["Social support: Asha acts as a dissenter / disobedient model", "This breaks the pressure to obey so colleagues feel freer to refuse too",
           "Locus of control: Asha has an internal LOC - believes she controls her own behaviour", "Internals rely less on others' opinions so are more likely to resist"], d=2),
        P("Briefly evaluate social support as an explanation of resistance to social influence.", 4,
          ["Support: Allen and Levine - conformity fell with a dissenter, even one with poor eyesight", "So it is the breaking of unanimity, not the dissenter's competence, that matters",
           "Support: Gamson et al. - groups rebelled more than Milgram's individuals (29 of 33 groups)", "Limitation: much research is lab-based / low ecological validity"], d=3),
    ]),
    Q("SI-19", "resistance", title="Locus of control: evaluation", parts=[
        P("Outline what is meant by the locus of control continuum.", 2,
          ["Rotter's idea that people range from high internal to high external", "Internals believe outcomes are due to their own effort; externals believe outcomes are due to luck / fate / others"], d=1),
        P("Discuss locus of control as an explanation of resistance to social influence.", 8,
          lv(8) + ["AO1: Internals more likely to resist pressure; more self-confident, less need for approval",
                   "AO3: Support: Holland - 37% of internals disobeyed in Milgram-type study vs 23% of externals",
                   "AO3: Contradicting: Twenge et al. - people became more external over 40 years yet more resistant to obedience",
                   "AO3: Rotter: LOC matters most in new situations, little effect in familiar ones - limited role",
                   "AO3: Alternative: social support also explains resistance"], d=3),
    ]),
    Q("SI-20", "minority-influence", title="Consistency, commitment and flexibility", parts=[
        P("Read the item and then answer the question that follows.<br>Two students campaign for a meat-free day in the school canteen. They always "
          "give the same arguments, wear badges every day and still turn up to campaign after being laughed at. When teachers raise costs, they agree to start "
          "with one term as a trial.<br>Use your knowledge of minority influence to explain how the students might change others' views.", 6,
          lv(6, "apply") + ["AO2: Consistency - same arguments every day (synchronic / diachronic) makes others rethink",
                            "AO2: Commitment - campaigning after being mocked shows personal sacrifice (augmentation principle)",
                            "AO2: Flexibility - agreeing to a trial shows they are not rigid / dogmatic",
                            "AO2: Snowball effect - as more students switch, change speeds up; deeper processing leads to conversion / internalisation"], d=3),
        P("Explain one limitation of research into minority influence.", 2,
          ["Studies often use artificial tasks, e.g. naming slide colours (Moscovici)", "Real minorities (e.g. political) face much more hostility, so findings may not generalise"], d=2),
    ]),
    # ================================================================== Memory
    Q("MEM-18", "wmm", title="Episodic buffer and evaluation", parts=[
        P("Outline the role of the episodic buffer in the working memory model.", 3,
          ["Added by Baddeley in 2000", "Temporary store integrating visual, spatial and verbal information (and time sequencing)", "Links working memory to LTM; limited capacity (about 4 chunks)"], d=2),
        P("Evaluate the working memory model.", 8,
          lv(8) + ["AO1: Central executive, phonological loop, visuo-spatial sketchpad, episodic buffer",
                   "AO3: Support from KF - damaged verbal STM but intact visual STM, suggests separate stores",
                   "AO3: Dual-task performance (Baddeley et al.) - two visual tasks interfere, a visual and a verbal task do not",
                   "AO3: Central executive is poorly defined / vague (single component?)",
                   "AO3: Clinical evidence from single cases; brain damage may have caused other changes"], d=3),
    ]),
    Q("MEM-19", "forgetting", title="Forgetting in a scenario", parts=[
        P("Read the item and then answer the question that follows.<br>Jack learned French at school and is now learning Spanish. When he tries to "
          "say a Spanish word he often says the French one instead. In his Spanish exam he does better in the classroom where he had his lessons than in "
          "the sports hall.<br>Identify and explain the explanations of forgetting shown in the item.", 4,
          ["Proactive interference: older (French) learning disrupts recall of newer (Spanish) learning", "Similar material (two languages) makes interference more likely",
           "Retrieval failure / context-dependent forgetting: cues from the classroom are missing in the sports hall",
           "Encoding specificity principle (Tulving): cues present at encoding help recall"], d=2),
        P("Explain one limitation of interference as an explanation of forgetting.", 2,
          ["Most studies use artificial word lists, unlike everyday memory", "So it may explain only a small part of real-life forgetting / interference can be overcome with cues (Tulving and Psotka)"], d=3),
    ]),
    # ================================================================== Attachment
    Q("ATT-20", "strange-situation", title="Types of attachment", parts=[
        P("Briefly describe how infants of each of the three main attachment types behave in the Strange Situation.", 3,
          ["Secure: moderate separation anxiety, easily comforted on reunion", "Insecure-avoidant: little separation anxiety, little interest on reunion",
           "Insecure-resistant: high separation and stranger anxiety, resists comfort on reunion"], d=1),
        P("Explain one limitation of the Strange Situation as a way of measuring attachment.", 3,
          ["May be culture-bound - based on US norms", "E.g. Japanese infants show high distress because they are rarely separated from mothers (Takahashi)",
           "So it may not be valid in other cultures / imposed etic"], d=3),
    ]),
    Q("ATT-21", "deprivation", title="Maternal deprivation in a scenario", parts=[
        P("Read the item and then answer the question that follows.<br>Leah spent long periods in hospital between the ages of 1 and 3 and was "
          "rarely visited. As a teenager she finds it hard to concentrate in class and seems not to care how her actions affect others.<br>"
          "Use Bowlby's theory of maternal deprivation to explain Leah's behaviour.", 4,
          ["Separation without substitute emotional care before 30 months (critical period) causes deprivation", "Leah was separated during this period and rarely visited",
           "Intellectual development affected - low concentration / IQ (Goldfarb)", "Emotional development affected - affectionless psychopathy, lack of guilt / empathy (44 thieves)"], d=2),
        P("Explain one criticism of Bowlby's 44 thieves study.", 2,
          ["Bowlby carried out the interviews and diagnoses himself - investigator bias", "Other factors e.g. family conflict / poverty could explain the delinquency"], d=3),
    ]),
    Q("ATT-22", "later-relationships", title="Internal working model", parts=[
        P("Explain what is meant by the internal working model.", 2,
          ["A mental representation of the first attachment relationship", "Acts as a template for future relationships / expectations of love and care"], d=1),
        P("Outline research into the influence of early attachment on adult relationships.", 4,
          ["Hazan and Shaver - love quiz in a newspaper (620 replies)", "Securely attached adults reported longer, happier relationships",
           "Insecure-avoidant adults showed jealousy / fear of intimacy", "Attachment type was associated with love style"], d=2),
    ]),
    Q("ATT-23", "later-relationships", title="Influence of early attachment: essay", parts=[
        P("Identify one way in which early attachment type might affect a person's relationships as a parent.", 1,
          ["People tend to form the same attachment type with their children (Bailey et al.) / internal working model passed on"], d=1),
        P("Discuss the influence of early attachment on childhood and adult relationships.", 16,
          lv(16) + ["AO1: Internal working model (Bowlby) as a template",
                    "AO1: Childhood: secure children form better friendships, insecure-avoidant more likely to be bullied (Myron-Wilson and Smith)",
                    "AO1: Adulthood: Hazan and Shaver love quiz; parenting - Bailey et al.",
                    "AO3: Most studies are retrospective, self-report - validity issues",
                    "AO3: Associations are correlational; temperament may influence both",
                    "AO3: Probabilistic: Clarke and Clarke - people can still form healthy relationships; deterministic view is too strong",
                    "AO3: Effects often weak / inconsistent (Fearon and Roisman)"], d=4),
    ]),
    # ================================================================== Psychopathology
    Q("PSY-20", "abnormality", title="Deviation from social norms and failure to function", parts=[
        P("Read the item and then answer the question that follows.<br>Rob has stopped going to work, does not answer the door and wears the same "
          "clothes for weeks. His neighbours say he shouts at people in the street.<br>Explain how two definitions of abnormality could be used to classify "
          "Rob's behaviour as abnormal.", 4,
          ["Failure to function adequately - cannot cope with everyday living (not working, not washing)", "Rosenhan and Seligman: maladaptive / causes others distress",
           "Deviation from social norms - shouting at people breaks unwritten rules", "Behaviour is unusual / unacceptable in his culture"], d=2),
        P("Explain one limitation of deviation from social norms as a definition of abnormality.", 2,
          ["Norms vary between cultures / over time - culturally relative", "Risk of human rights abuse - e.g. drapetomania / homosexuality once classed as abnormal"], d=2),
    ]),
    # ================================================================== Approaches
    Q("APP-17", "cognitive-biological", title="Schemas and genotype", parts=[
        P("Explain what is meant by a schema, using an example.", 2,
          ["A mental framework of beliefs and expectations from experience", "Example: a 'restaurant' schema - being seated, ordering, paying"], d=1),
        P("Distinguish between genotype and phenotype.", 2,
          ["Genotype: a person's actual genetic make-up", "Phenotype: how genes are expressed, influenced by environment (e.g. PKU managed by diet)"], d=1),
        P("Evaluate the biological approach.", 8,
          lv(8) + ["AO1: Behaviour explained by genes, neurochemistry, brain structure, evolution",
                   "AO3: Scientific methods - scans, twin studies - objective and replicable",
                   "AO3: Real-world application: drug therapies (SSRIs)",
                   "AO3: Determinist - ignores free will; may affect legal responsibility",
                   "AO3: Causal conclusions hard - neurochemical links are correlational (serotonin and depression)"], d=3),
    ]),
    Q("APP-18", "psychodynamic", title="Psychosexual stages", parts=[
        P("Outline Freud's psychosexual stages.", 4,
          ["Oral (0-1): mouth focus; fixation - smoking / sarcasm", "Anal (1-3): retaining / expelling faeces; anal retentive / expulsive",
           "Phallic (3-6): genitals, Oedipus / Electra complex", "Latency and genital (puberty): sexual desires repressed then conscious; fixation in earlier stages affects later personality"], d=2),
        P("Explain one strength and one limitation of the psychodynamic approach.", 4,
          ["Strength: explanatory power - links childhood experience to adult behaviour; used to explain e.g. moral development", "Introduced psychotherapy / talking cures",
           "Limitation: untestable concepts (unconscious) - not falsifiable (Popper)", "Based on case studies e.g. Little Hans - hard to generalise"], d=3),
    ]),
    Q("APP-19", "humanistic", title="Hierarchy of needs and congruence", parts=[
        P("Outline Maslow's hierarchy of needs.", 3,
          ["Pyramid of needs: physiological, safety, love and belongingness, esteem, self-actualisation", "Lower deficiency needs must be met before higher ones",
           "Self-actualisation: reaching one's full potential"], d=1),
        P("Explain what Rogers meant by congruence and conditions of worth.", 4,
          ["Congruence: self-concept matches the ideal self", "Large gap (incongruence) leads to low self-worth",
           "Conditions of worth: parents give love only if the child behaves in certain ways", "Leads to incongruence; unconditional positive regard needed instead"], d=2),
    ]),
    Q("APP-20", "humanistic", title="Humanistic psychology: evaluation", parts=[
        P("Read the item and then answer the question that follows.<br>Priya's parents only praise her when she gets top marks. She feels she is a "
          "failure because she wants to be a talented artist but believes she is not good enough.<br>Use the humanistic approach to explain Priya's feelings.", 4,
          ["Conditions of worth - praise only for top marks / conditional love", "Incongruence between self-concept (failure) and ideal self (talented artist)",
           "Leads to low self-esteem / anxiety", "Client-centred therapy / unconditional positive regard could help her move towards self-actualisation"], d=2),
        P("Evaluate the humanistic approach.", 8,
          lv(8) + ["AO1: Free will, self-actualisation, hierarchy of needs, congruence, client-centred therapy",
                   "AO3: Not reductionist - holistic, more valid in real-life contexts",
                   "AO3: Positive approach; promotes growth",
                   "AO3: Limited application - counselling helps mild problems more than severe ones",
                   "AO3: Cultural bias - individualist values (self-actualisation) may not suit collectivist cultures",
                   "AO3: Untestable concepts - lacks empirical evidence"], d=3),
    ]),
    # ================================================================== Biopsychology
    Q("BIO-17", "rhythms", title="Pacemakers and zeitgebers", parts=[
        P("Outline the role of the suprachiasmatic nucleus in the sleep-wake cycle.", 3,
          ["SCN in the hypothalamus is the master endogenous pacemaker", "Receives light information from the optic chiasm - resets the clock",
           "Sends signals to the pineal gland which releases melatonin at night (induces sleep)"], d=2),
        P("Read the item and then answer the question that follows.<br>Tom flies from London to New York. For several days he wakes at 3 a.m. and "
          "feels tired in the afternoon.<br>Explain Tom's experience with reference to endogenous pacemakers and exogenous zeitgebers.", 4,
          ["Endogenous pacemaker / SCN still set to UK time", "So body clock and local time are desynchronised (jet lag)",
           "Exogenous zeitgebers such as light and meal times in New York gradually entrain / reset the clock", "Advice: get outside in daylight"], d=2),
    ]),
    Q("BIO-18", "studying-brain", title="fMRI and EEG", parts=[
        P("Outline how fMRI is used to study the brain.", 2,
          ["Detects changes in blood oxygenation / flow in active areas", "Produces 3-D images showing which areas are active during a task"], d=1),
        P("Explain one strength and one limitation of EEG compared with fMRI.", 4,
          ["Strength: EEG has excellent temporal resolution (milliseconds)", "fMRI has a lag of about 1-4 seconds",
           "Limitation: EEG has poor spatial resolution - general signal from thousands of neurons", "Cannot locate activity in deeper regions, unlike fMRI"], d=3),
        P("Explain what is meant by an event-related potential (ERP).", 2,
          ["Brainwaves triggered by a specific stimulus / event", "Isolated from the EEG using statistical averaging"], d=2),
    ]),
    Q("BIO-19", "studying-brain", title="Ways of studying the brain: essay", parts=[
        P("Identify one way of studying the brain that is carried out after death.", 1, ["Post-mortem examination (e.g. Broca's patient Tan)"], d=1),
        P("Discuss ways of studying the brain.", 8,
          lv(8) + ["AO1: fMRI, EEG, ERPs, post-mortem examinations - how each works",
                   "AO3: fMRI: non-invasive, good spatial resolution, but expensive and poor temporal resolution; shows correlation not causation",
                   "AO3: EEG / ERPs: cheap and high temporal resolution, but poor spatial resolution; ERPs lack standardisation",
                   "AO3: Post-mortems: detailed examination of deep areas; but cause of damage unclear, consent issues"], d=3),
    ]),
]
