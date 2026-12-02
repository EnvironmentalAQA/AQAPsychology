"""AQA A-level Psychology (7182) topic tree, from the specification (v1.4).

Papers (96 marks, 2 hours each; the 24-mark sections are fixed):
  7182/1 Introductory topics: A Social influence, B Memory, C Attachment, D Psychopathology (24 each)
  7182/2 Psychology in context: A Approaches (24), B Biopsychology (24), C Research methods (48)
  7182/3 Issues and options: A Issues and debates (24); B one of Relationships / Gender / Cognition and development;
         C one of Schizophrenia / Eating behaviour / Stress; D one of Aggression / Forensic psychology / Addiction (24 each)
Every real question records its section heading (and, on Paper 3, its option topic), so topics are sorted within the
right section; `kw` are (regex, weight) pairs used for that (gen/pastidx.py).
"""

SECTIONS = [
    {"n": 1, "name": "Social influence", "short": "Social influence", "papers": (1,), "letter": "A", "group": "Paper 1"},
    {"n": 2, "name": "Memory", "short": "Memory", "papers": (1,), "letter": "B", "group": "Paper 1"},
    {"n": 3, "name": "Attachment", "short": "Attachment", "papers": (1,), "letter": "C", "group": "Paper 1"},
    {"n": 4, "name": "Psychopathology", "short": "Psychopathology", "papers": (1,), "letter": "D", "group": "Paper 1"},
    {"n": 5, "name": "Approaches in psychology", "short": "Approaches", "papers": (2,), "letter": "A", "group": "Paper 2"},
    {"n": 6, "name": "Biopsychology", "short": "Biopsychology", "papers": (2,), "letter": "B", "group": "Paper 2"},
    {"n": 7, "name": "Research methods", "short": "Research methods", "papers": (2,), "letter": "C", "group": "Paper 2"},
    {"n": 8, "name": "Issues and debates in psychology", "short": "Issues and debates", "papers": (3,), "letter": "A", "group": "Paper 3"},
    {"n": 9, "name": "Relationships", "short": "Relationships", "papers": (3,), "letter": "B", "group": "Paper 3 options", "option": "REL"},
    {"n": 10, "name": "Gender", "short": "Gender", "papers": (3,), "letter": "B", "group": "Paper 3 options", "option": "GEN"},
    {"n": 11, "name": "Cognition and development", "short": "Cognition and development", "papers": (3,), "letter": "B", "group": "Paper 3 options", "option": "CD"},
    {"n": 12, "name": "Schizophrenia", "short": "Schizophrenia", "papers": (3,), "letter": "C", "group": "Paper 3 options", "option": "SCZ"},
    {"n": 13, "name": "Eating behaviour", "short": "Eating behaviour", "papers": (3,), "letter": "C", "group": "Paper 3 options", "option": "EAT"},
    {"n": 14, "name": "Stress", "short": "Stress", "papers": (3,), "letter": "C", "group": "Paper 3 options", "option": "STR"},
    {"n": 15, "name": "Aggression", "short": "Aggression", "papers": (3,), "letter": "D", "group": "Paper 3 options", "option": "AGG"},
    {"n": 16, "name": "Forensic psychology", "short": "Forensic", "papers": (3,), "letter": "D", "group": "Paper 3 options", "option": "FOR"},
    {"n": 17, "name": "Addiction", "short": "Addiction", "papers": (3,), "letter": "D", "group": "Paper 3 options", "option": "ADD"},
]
MODULES = SECTIONS
OPTIONS = {s["option"]: s["n"] for s in SECTIONS if s.get("option")}
OPTION_NAME = {s["option"]: s["name"] for s in SECTIONS if s.get("option")}
OPTION_GROUP = {"B": ["REL", "GEN", "CD"], "C": ["SCZ", "EAT", "STR"], "D": ["AGG", "FOR", "ADD"]}
# heading text in the papers -> section number (Paper 3 option topics use the "Topic:" line)
HEADING = {"Social influence": 1, "Memory": 2, "Attachment": 3, "Psychopathology": 4, "Approaches": 5, "Biopsychology": 6,
           "Research methods": 7, "Issues and debates": 8, "Relationships": 9, "Gender": 10, "Cognition and development": 11,
           "Schizophrenia": 12, "Eating behaviour": 13, "Stress": 14, "Aggression": 15, "Forensic": 16, "Addiction": 17}

PAPERS = {
    1: {"code": "7182/1", "name": "Paper 1", "long": "Introductory topics in psychology", "marks": 96, "time": "2 hours", "minutes": 120,
        "sections": (1, 2, 3, 4), "layout": "Four 24-mark sections: A Social influence, B Memory, C Attachment, D Psychopathology. "
                                           "Multiple-choice, short-answer and extended writing (up to 16 marks)."},
    2: {"code": "7182/2", "name": "Paper 2", "long": "Psychology in context", "marks": 96, "time": "2 hours", "minutes": 120,
        "sections": (5, 6, 7), "layout": "A Approaches (24), B Biopsychology (24), C Research methods (48, including maths skills)."},
    3: {"code": "7182/3", "name": "Paper 3", "long": "Issues and options in psychology", "marks": 96, "time": "2 hours", "minutes": 120,
        "sections": (8, 9, 10, 11, 12, 13, 14, 15, 16, 17), "layout": "A Issues and debates (24, compulsory); B, C and D: one option each "
                                                                      "(24 each) from Relationships / Gender / Cognition and development; "
                                                                      "Schizophrenia / Eating behaviour / Stress; Aggression / Forensic / Addiction."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]
REQUIRED_PRACTICALS = []

# (code, slug, name, section, summary, keywords)
_T = [
    # ---------------------------------------------------------------- Paper 1
    ("4.1.1a", "conformity", "Conformity and social roles", 1,
     "Types of conformity (internalisation, identification, compliance); explanations (informational and normative social influence); variables affecting "
     "conformity (group size, unanimity, task difficulty) as investigated by Asch; conformity to social roles as investigated by Zimbardo.",
     [(r"conform", 4), (r"asch", 6), (r"zimbardo|prison|social roles?", 6), (r"internalisation|identification|compliance", 5), (r"normative|informational", 5), (r"unanimity|group size|task difficulty", 5)]),
    ("4.1.1b", "obedience", "Obedience", 1,
     "Milgram's research; situational variables (proximity, location, uniform); situational explanations (agentic state, legitimacy of authority); "
     "dispositional explanation: the Authoritarian Personality.",
     [(r"obe(y|dience|dient)", 6), (r"milgram", 6), (r"agentic|autonomous", 6), (r"legitima", 5), (r"authoritarian", 6), (r"proximity|uniform|location", 3)]),
    ("4.1.1c", "resistance", "Resistance to social influence", 1,
     "Explanations of resistance to social influence, including social support and locus of control.",
     [(r"resist", 6), (r"locus of control", 7), (r"social support", 5), (r"internal|external", 1)]),
    ("4.1.1d", "minority-influence", "Minority influence and social change", 1,
     "Minority influence including reference to consistency, commitment and flexibility; the role of social influence processes in social change.",
     [(r"minority", 7), (r"consisten|commitment|flexibility", 4), (r"social change", 7), (r"moscovici", 6), (r"snowball", 5)]),
    ("4.1.2a", "msm", "Multi-store model and types of long-term memory", 2,
     "The multi-store model of memory: sensory register, short-term memory and long-term memory; coding, capacity and duration. Types of long-term memory: "
     "episodic, semantic, procedural.",
     [(r"multi-store|multistore|sensory register", 7), (r"capacity|duration|coding", 4), (r"episodic|semantic|procedural", 6), (r"long-term memory|short-term memory", 2)]),
    ("4.1.2b", "wmm", "The working memory model", 2,
     "The working memory model: central executive, phonological loop, visuo-spatial sketchpad and episodic buffer; features of the model: coding and capacity.",
     [(r"working memory", 7), (r"central executive|phonological|articulatory|visuo-?spatial|episodic buffer|sketchpad", 7), (r"dual task|dual-task", 5), (r"kf\b|k\.f\.", 4)]),
    ("4.1.2c", "forgetting", "Explanations for forgetting", 2,
     "Explanations for forgetting: proactive and retroactive interference and retrieval failure due to absence of cues.",
     [(r"forget", 5), (r"interference|proactive|retroactive", 7), (r"retrieval failure|cue", 6), (r"context-dependent|state-dependent", 6)]),
    ("4.1.2d", "eyewitness", "Eyewitness testimony and the cognitive interview", 2,
     "Factors affecting the accuracy of eyewitness testimony: misleading information (leading questions, post-event discussion) and anxiety; "
     "improving accuracy, including the use of the cognitive interview.",
     [(r"eyewitness|witness", 6), (r"leading question|misleading|post-event", 7), (r"anxiety", 2), (r"cognitive interview", 8), (r"loftus", 6)]),
    ("4.1.3a", "caregiver-infant", "Caregiver–infant interactions and stages of attachment", 3,
     "Caregiver–infant interactions in humans: reciprocity and interactional synchrony. Stages of attachment identified by Schaffer; multiple attachments "
     "and the role of the father.",
     [(r"reciprocity|interactional synchrony", 7), (r"schaffer|stages of attachment|multiple attachment", 7), (r"father", 6), (r"caregiver", 1)]),
    ("4.1.3b", "attachment-explanations", "Animal studies and explanations of attachment", 3,
     "Animal studies of attachment: Lorenz and Harlow. Explanations of attachment: learning theory and Bowlby's monotropic theory; internal working models, "
     "critical period.",
     [(r"lorenz|harlow|imprint|monkey|geese|goslings", 7), (r"learning theory|cupboard love|classical conditioning|operant", 5), (r"monotrop|bowlby's theory|critical period|internal working", 6)]),
    ("4.1.3c", "strange-situation", "Types of attachment and cultural variations", 3,
     "Ainsworth's 'Strange Situation'; types of attachment: secure, insecure-avoidant and insecure-resistant. Cultural variations in attachment, including "
     "van IJzendoorn.",
     [(r"strange situation|ainsworth", 8), (r"secure|insecure|avoidant|resistant", 5), (r"cultur", 4), (r"van ijzendoorn|ijzendoorn", 8)]),
    ("4.1.3d", "deprivation", "Maternal deprivation and Romanian orphan studies", 3,
     "Bowlby's theory of maternal deprivation; Romanian orphan studies: effects of institutionalisation.",
     [(r"maternal deprivation|deprivation", 7), (r"romanian|orphan|institutional", 7), (r"44 thieves|forty-four|affectionless", 6), (r"rutter", 5)]),
    ("4.1.3e", "later-relationships", "Early attachment and later relationships", 3,
     "The influence of early attachment on childhood and adult relationships, including the role of the internal working model.",
     [(r"later relationships|adult relationships|childhood relationships", 7), (r"internal working model", 4), (r"love quiz|hazan|shaver", 7)]),
    ("4.1.4a", "abnormality", "Definitions of abnormality", 4,
     "Definitions of abnormality: deviation from social norms, failure to function adequately, statistical infrequency and deviation from ideal mental health.",
     [(r"abnormal", 5), (r"social norms|statistical infrequency|failure to function|ideal mental health", 8)]),
    ("4.1.4b", "phobias", "Phobias: characteristics and the behavioural approach", 4,
     "Behavioural, emotional and cognitive characteristics of phobias. The behavioural approach to explaining (two-process model) and treating "
     "(systematic desensitisation, flooding) phobias.",
     [(r"phobi", 7), (r"two-process|two process", 7), (r"systematic desensiti[sz]ation|flooding", 8), (r"conditioning", 2)]),
    ("4.1.4c", "depression", "Depression: characteristics and the cognitive approach", 4,
     "Characteristics of depression. The cognitive approach to explaining (Beck's negative triad, Ellis's ABC model) and treating (CBT) depression.",
     [(r"depress", 7), (r"negative triad|beck|ellis|abc model|irrational", 7), (r"cognitive behaviour(al)? therapy|\bcbt\b", 5)]),
    ("4.1.4d", "ocd", "OCD: characteristics and the biological approach", 4,
     "Characteristics of OCD. The biological approach to explaining (genetic and neural explanations) and treating (drug therapy) OCD.",
     [(r"\bocd\b|obsessive|compulsi", 7), (r"genetic|neural|serotonin|ssri|drug therap", 3)]),
    # ---------------------------------------------------------------- Paper 2
    ("4.2.1a", "origins-learning", "Origins of psychology and learning approaches", 5,
     "Wundt, introspection and the emergence of psychology as a science. Learning approaches: the behaviourist approach (classical and operant conditioning, "
     "Pavlov, Skinner) and social learning theory (imitation, identification, modelling, vicarious reinforcement, mediational processes, Bandura).",
     [(r"wundt|introspection", 8), (r"behaviourist|behaviourism|classical conditioning|operant|pavlov|skinner|reinforcement", 5),
      (r"social learning|bandura|vicarious|modelling|mediational", 6)]),
    ("4.2.1b", "cognitive-biological", "The cognitive and biological approaches", 5,
     "The cognitive approach: internal mental processes, schema, theoretical and computer models, cognitive neuroscience. The biological approach: genes, "
     "biological structures, neurochemistry, evolution, genotype and phenotype.",
     [(r"cognitive approach|schema|computer model|cognitive neuroscience|theoretical model", 6), (r"biological approach|genotype|phenotype|neurochemi|evolution", 6)]),
    ("4.2.1c", "psychodynamic", "The psychodynamic approach", 5,
     "The role of the unconscious; the structure of personality (Id, Ego, Superego); defence mechanisms (repression, denial, displacement); psychosexual stages.",
     [(r"psychodynamic|freud|unconscious", 7), (r"\bid\b|ego|superego", 6), (r"defence mechanism|repression|denial|displacement", 7), (r"psychosexual|oedipus|oral|anal|phallic", 6)]),
    ("4.2.1d", "humanistic", "Humanistic psychology and comparison of approaches", 5,
     "Humanistic psychology: free will, self-actualisation and Maslow's hierarchy of needs, focus on the self, congruence, conditions of worth, "
     "counselling (Rogers). Comparison of approaches.",
     [(r"humanistic|maslow|rogers|self-actuali[sz]|hierarchy of needs|congruence|conditions of worth", 7), (r"compar", 2)]),
    ("4.2.2a", "nervous-endocrine", "Nervous and endocrine systems; neurons", 6,
     "Divisions of the nervous system; structure and function of sensory, relay and motor neurons; synaptic transmission, excitation and inhibition; "
     "the endocrine system; the fight-or-flight response including adrenaline.",
     [(r"nervous system|somatic|autonomic|sympathetic|parasympathetic", 6), (r"neuron|synap|neurotransmitter|excitat|inhibit", 6),
      (r"endocrine|gland|hormone|adrenaline|fight[- ]or[- ]flight", 6)]),
    ("4.2.2b", "localisation", "Localisation, lateralisation and plasticity", 6,
     "Localisation of function: motor, somatosensory, visual, auditory and language centres (Broca's and Wernicke's areas). Hemispheric lateralisation and "
     "split-brain research. Plasticity and functional recovery after trauma.",
     [(r"locali[sz]ation|motor area|somatosensory|visual centre|auditory centre", 6), (r"broca|wernicke", 7), (r"lateralisation|hemispher|split[- ]brain|sperry", 7),
      (r"plasticity|functional recovery|trauma", 7)]),
    ("4.2.2c", "studying-brain", "Ways of studying the brain", 6,
     "Scanning techniques (fMRI), electroencephalogram (EEGs) and event-related potentials (ERPs); post-mortem examinations.",
     [(r"fmri|\beeg|\berp|event-related|electroencephalo", 8), (r"post-mortem|post mortem", 8), (r"scan", 3)]),
    ("4.2.2d", "rhythms", "Biological rhythms", 6,
     "Circadian, infradian and ultradian rhythms; the effect of endogenous pacemakers and exogenous zeitgebers on the sleep/wake cycle.",
     [(r"circadian|infradian|ultradian", 8), (r"endogenous pacemaker|exogenous zeitgeber|zeitgeber|suprachiasmatic|\bscn\b", 8), (r"sleep", 3), (r"rhythm", 5)]),
    ("4.2.3a", "rm-methods", "Research methods", 7,
     "Experimental method (laboratory, field, natural and quasi-experiments); observational techniques; self-report techniques (questionnaires, interviews); "
     "correlations; content analysis and coding; case studies.",
     [(r"laboratory experiment|field experiment|natural experiment|quasi", 6), (r"observation|naturalistic|covert|overt|participant observation|behavioural categor|event sampling|time sampling", 6),
      (r"questionnaire|interview|self-report|open question|closed question", 5), (r"correlation", 4), (r"content analysis|thematic analysis|coding", 6), (r"case study", 5)]),
    ("4.2.3b", "rm-design", "Scientific processes and research design", 7,
     "Aims and hypotheses (directional, non-directional); sampling; pilot studies; experimental designs (independent groups, repeated measures, matched pairs); "
     "variables, operationalisation and control; extraneous and confounding variables; demand characteristics and investigator effects; randomisation and "
     "standardisation; ethics; peer review; the economy.",
     [(r"hypothes", 5), (r"sampl", 4), (r"pilot", 6), (r"independent groups|repeated measures|matched pairs|experimental design", 7),
      (r"operationali|independent variable|dependent variable|extraneous|confounding", 5), (r"demand characteristics|investigator effect|randomi|standardi|counterbalanc", 5),
      (r"ethic|consent|debrief", 3), (r"peer review|economy", 6)]),
    ("4.2.3c", "rm-data", "Data handling and analysis", 7,
     "Quantitative and qualitative data; primary and secondary data, meta-analysis; descriptive statistics (mean, median, mode, range, standard deviation); "
     "percentages and other calculations; presentation of data (tables, graphs, scattergrams, histograms); distributions (normal and skewed).",
     [(r"mean|median|mode|range|standard deviation|percentage", 4), (r"quantitative|qualitative|primary data|secondary data|meta-analysis", 5),
      (r"graph|histogram|bar chart|scattergram|table", 3), (r"skew|normal distribution", 6), (r"calculat|decimal|significant figures|ratio|fraction", 3)]),
    ("4.2.3d", "rm-inferential", "Inferential testing", 7,
     "Probability and significance; use of statistical tables and critical values; the sign test; factors affecting the choice of test (Spearman's rho, "
     "Pearson's r, Wilcoxon, Mann-Whitney, related and unrelated t-tests, chi-squared); Type I and Type II errors.",
     [(r"sign test", 8), (r"significan|critical value|calculated value|probability|p ?[<≤]", 5), (r"spearman|pearson|wilcoxon|mann-whitney|chi-squared|t-test|statistical test", 7),
      (r"type i|type ii", 7), (r"level of measurement|nominal|ordinal|interval", 5)]),
    ("4.2.3e", "rm-science", "Psychology as a science and reporting research", 7,
     "Features of science: objectivity and the empirical method, replicability and falsifiability, theory construction and hypothesis testing, paradigms "
     "and paradigm shifts; reporting psychological investigations (abstract, introduction, method, results, discussion, referencing); reliability "
     "(test-retest, inter-observer) and validity (face, concurrent, ecological, temporal).",
     [(r"falsifiab|replicab|paradigm|empirical|objectiv", 7), (r"abstract|referenc|discussion section|method section|report", 5),
      (r"reliab|test-retest|inter-observer|inter-rater", 5), (r"validity|ecological|concurrent|face validity|temporal", 5)]),
    # ---------------------------------------------------------------- Paper 3 issues and debates
    ("4.3.1a", "bias", "Gender and culture in psychology", 8,
     "Universality and bias: gender bias (androcentrism, alpha and beta bias); cultural bias (ethnocentrism, cultural relativism).",
     [(r"gender bias|androcentr|alpha bias|beta bias", 8), (r"cultur(al)? bias|ethnocentr|cultural relativism", 8), (r"universal", 4)]),
    ("4.3.1b", "free-will", "Free will and determinism", 8,
     "Free will and determinism: hard and soft determinism; biological, environmental and psychic determinism; the scientific emphasis on causal explanations.",
     [(r"free will|determinis", 8), (r"psychic|hard|soft", 2)]),
    ("4.3.1c", "nature-nurture", "The nature–nurture debate", 8,
     "The nature–nurture debate: the relative importance of heredity and environment; the interactionist approach.",
     [(r"nature|nurture", 7), (r"interactionis|heredity|diathesis", 6)]),
    ("4.3.1d", "holism", "Holism and reductionism", 8,
     "Holism and reductionism: levels of explanation; biological and environmental (stimulus–response) reductionism.",
     [(r"holis|reductionis", 8), (r"levels of explanation", 7)]),
    ("4.3.1e", "idiographic-ethics", "Idiographic and nomothetic approaches; ethical implications", 8,
     "Idiographic and nomothetic approaches to psychological investigation. Ethical implications of research studies and theory, including reference to "
     "social sensitivity.",
     [(r"idiographic|nomothetic", 8), (r"ethical implication|socially sensitive|social sensitivity", 8)]),
    # ---------------------------------------------------------------- Paper 3 options
    ("4.3.2a", "rel-attraction", "Evolution and attraction", 9,
     "The evolutionary explanations for partner preferences: sexual selection and human reproductive behaviour. Factors affecting attraction in romantic "
     "relationships: self-disclosure, physical attractiveness (matching hypothesis), filter theory.",
     [(r"sexual selection|reproductive|intra-sexual|inter-sexual|anisogamy", 7), (r"self-disclosure", 7), (r"physical attractiveness|matching hypothesis|halo", 7), (r"filter theory|similarity|complementarity", 7)]),
    ("4.3.2b", "rel-theories", "Theories of romantic relationships", 9,
     "Social exchange theory, equity theory and Rusbult's investment model of commitment, satisfaction, comparison with alternatives and investment. "
     "Relationship breakdown: Duck's phase model.",
     [(r"social exchange|equity theory|investment model|rusbult", 8), (r"duck|breakdown|dissolution|phase model", 7), (r"comparison level|commitment|satisfaction", 4)]),
    ("4.3.2c", "rel-virtual", "Virtual and parasocial relationships", 9,
     "Virtual relationships in social media: self-disclosure, effects of absence of gating. Parasocial relationships: levels, the absorption-addiction model "
     "and the attachment theory explanation.",
     [(r"virtual|social media|online|gating|computer-mediated", 6), (r"parasocial|celebrit|absorption|addiction model", 8)]),
    ("4.3.3a", "gen-biology", "Sex, gender and biological influences", 10,
     "Sex and gender; sex-role stereotypes; androgyny and measuring androgyny (Bem Sex Role Inventory). The role of chromosomes and hormones (testosterone, "
     "oestrogen, oxytocin); atypical sex chromosome patterns: Klinefelter's and Turner's syndromes.",
     [(r"androgyn|bem|bsri", 7), (r"chromosom|hormone|testosterone|oestrogen|oxytocin", 6), (r"klinefelter|turner", 8), (r"sex-role stereotyp|stereotyp", 4)]),
    ("4.3.3b", "gen-cognitive", "Cognitive explanations of gender development", 10,
     "Kohlberg's theory: gender identity, gender stability and gender constancy; gender schema theory.",
     [(r"kohlberg|gender constancy|gender stability|gender identity", 8), (r"gender schema|schema", 6)]),
    ("4.3.3c", "gen-social", "Psychodynamic, social learning and cultural influences on gender", 10,
     "The psychodynamic explanation (Oedipus and Electra complexes, identification and internalisation); social learning theory applied to gender; the "
     "influence of culture and media; atypical gender development: gender dysphoria.",
     [(r"oedipus|electra|psychodynamic|freud", 7), (r"social learning|reinforcement|imitation|modelling", 5), (r"cultur|media", 4), (r"dysphoria", 8), (r"identification", 2)]),
    ("4.3.4a", "cd-piaget", "Piaget's theory of cognitive development", 11,
     "Piaget's theory: schemas, assimilation, accommodation, equilibration; stages of intellectual development (object permanence, conservation, egocentrism, "
     "class inclusion).",
     [(r"piaget", 7), (r"assimilat|accommodat|equilibrat", 7), (r"conservation|egocentri|object permanence|class inclusion|sensorimotor|pre-?operational|formal operational|concrete operational", 7)]),
    ("4.3.4b", "cd-vygotsky", "Vygotsky and Baillargeon", 11,
     "Vygotsky's theory: the zone of proximal development and scaffolding. Baillargeon's explanation of early infant abilities: knowledge of the physical "
     "world, violation of expectation research.",
     [(r"vygotsky|zone of proximal|scaffold", 8), (r"baillargeon|violation of expectation|physical world", 8)]),
    ("4.3.4c", "cd-social-cognition", "Development of social cognition", 11,
     "Selman's levels of perspective-taking; theory of mind, including theory of mind as an explanation for autism; the Sally-Anne study; the role of the "
     "mirror neuron system in social cognition.",
     [(r"selman|perspective-taking", 8), (r"theory of mind|sally-anne|autis", 8), (r"mirror neuron", 8), (r"social cognition", 5)]),
    ("4.3.5a", "scz-classification", "Classification and diagnosis of schizophrenia", 12,
     "Classification of schizophrenia: positive symptoms (hallucinations, delusions) and negative symptoms (speech poverty, avolition). Reliability and "
     "validity in diagnosis and classification: co-morbidity, culture and gender bias, symptom overlap.",
     [(r"positive symptom|negative symptom|hallucination|delusion|speech poverty|avolition", 7), (r"diagnos|classif|reliab|validity|co-morbid|symptom overlap", 5)]),
    ("4.3.5b", "scz-explanations", "Explanations for schizophrenia", 12,
     "Biological explanations: family studies, genetics, the dopamine hypothesis, neural correlates. Psychological explanations: family dysfunction and "
     "cognitive explanations, including dysfunctional thought processing. The diathesis-stress model.",
     [(r"dopamine|genetic|family stud|twin|neural correlate", 6), (r"family dysfunction|double.bind|expressed emotion|schizophrenogenic", 7), (r"cognitive explanation|metarepresentation|central control", 7),
      (r"diathesis", 7)]),
    ("4.3.5c", "scz-treatments", "Treating schizophrenia", 12,
     "Drug therapy: typical and atypical antipsychotics. Cognitive behaviour therapy and family therapy; token economies in managing schizophrenia. The "
     "importance of an interactionist approach.",
     [(r"antipsychotic|drug therap|typical|atypical|chlorpromazine|clozapine", 7), (r"cognitive behaviour|\bcbt\b|family therapy|token econom", 7), (r"interactionis", 6)]),
    ("4.3.6a", "eat-control", "Food preferences and control of eating", 13,
     "Explanations for food preferences: the evolutionary explanation (neophobia, taste aversion) and the role of learning (social and cultural influences). "
     "Neural and hormonal mechanisms in the control of eating: the hypothalamus, ghrelin and leptin.",
     [(r"food preference|neophobia|taste aversion|evolutionary", 7), (r"hypothalamus|ghrelin|leptin|neural|hormonal", 7), (r"learning|social|cultur", 2)]),
    ("4.3.6b", "eat-anorexia", "Anorexia nervosa", 13,
     "Biological explanations for anorexia nervosa (genetic and neural); psychological explanations: family systems theory, social learning theory and "
     "cognitive theory.",
     [(r"anorexi", 8), (r"family systems|enmeshment|autonomy", 7), (r"distortion|irrational", 3)]),
    ("4.3.6c", "eat-obesity", "Obesity", 13,
     "Biological explanations for obesity (genetic and neural); psychological explanations: restraint theory, disinhibition and the boundary model; "
     "explanations for the success or failure of dieting.",
     [(r"obes", 8), (r"restraint theory|disinhibition|boundary model", 8), (r"diet", 5)]),
    ("4.3.7a", "str-physiology", "The physiology of stress", 14,
     "The physiology of stress: the general adaptation syndrome, the hypothalamic pituitary-adrenal system, the sympathomedullary pathway and the role of "
     "cortisol. The role of stress in illness, including reference to immunosuppression and cardiovascular disorders.",
     [(r"general adaptation|\bgas\b|hypothalamic|pituitary|adrenal|sympathomedullary|cortisol", 7), (r"immun|cardiovascular|illness", 6)]),
    ("4.3.7b", "str-sources", "Sources and measures of stress", 14,
     "Sources of stress: life changes and daily hassles; workplace stress (workload and control). Measuring stress: self-report scales (Social Readjustment "
     "Ratings Scale and Hassles and Uplifts Scale) and physiological measures (skin conductance response).",
     [(r"life change|daily hassle|hassles|workplace|workload|control", 6), (r"social readjustment|srrs|uplifts|skin conductance", 8)]),
    ("4.3.7c", "str-managing", "Individual differences and managing stress", 14,
     "Individual differences in stress: personality types A, B and C; hardiness. Managing and coping with stress: drug therapy (benzodiazepines, beta "
     "blockers), stress inoculation therapy and biofeedback; gender differences in coping; the role of social support.",
     [(r"type a|type b|type c|hardiness", 7), (r"benzodiazepine|beta.blocker|stress inoculation|biofeedback", 8), (r"social support|coping|gender difference", 5)]),
    ("4.3.8a", "agg-biological", "Biological and ethological explanations of aggression", 15,
     "Neural and hormonal mechanisms in aggression (the limbic system, serotonin, testosterone); genetic factors including the MAOA gene. The ethological "
     "explanation (innate releasing mechanisms, fixed action patterns); evolutionary explanations of human aggression.",
     [(r"limbic|amygdala|serotonin|testosterone|maoa|genetic", 6), (r"ethological|innate releasing|fixed action|lorenz", 8), (r"evolutionary", 5)]),
    ("4.3.8b", "agg-social", "Social psychological explanations of aggression", 15,
     "The frustration-aggression hypothesis; social learning theory as applied to human aggression; de-individuation.",
     [(r"frustration", 8), (r"social learning|bandura|bobo", 7), (r"de-?individuation|anonymity", 8)]),
    ("4.3.8c", "agg-institutional", "Institutional and media influences on aggression", 15,
     "Institutional aggression in the context of prisons: dispositional (importation model) and situational (deprivation model) explanations. Media "
     "influences on aggression, including computer games; desensitisation, disinhibition and cognitive priming.",
     [(r"institution|prison|importation|deprivation model", 7), (r"media|computer game|video game|violent", 6), (r"desensiti|disinhibition|priming", 7)]),
    ("4.3.9a", "for-profiling", "Offender profiling and measuring crime", 16,
     "Problems in defining crime; ways of measuring crime (official statistics, victim surveys, offender surveys). Offender profiling: the top-down approach "
     "(organised and disorganised offenders) and the bottom-up approach (investigative psychology, geographical profiling).",
     [(r"offender profil|top-down|bottom-up|organised|disorganised|geographical profil|investigative", 8), (r"official statistic|victim survey|offender survey|defining crime", 7)]),
    ("4.3.9b", "for-explanations", "Explanations of offending", 16,
     "Biological explanations: the atavistic form; genetic and neural explanations. Psychological explanations: Eysenck's theory of the criminal personality; "
     "cognitive explanations (level of moral reasoning, cognitive distortions including hostile attribution bias and minimalisation); differential "
     "association theory; psychodynamic explanations.",
     [(r"atavis|lombroso", 8), (r"eysenck|criminal personality|extravers|neurotic|psychotic", 7), (r"moral reasoning|hostile attribution|minimalisation|cognitive distortion", 8),
      (r"differential association", 8), (r"psychodynamic|superego|maternal deprivation", 5)]),
    ("4.3.9c", "for-dealing", "Dealing with offending behaviour", 16,
     "The aims of custodial sentencing and its psychological effects; recidivism. Behaviour modification in custody; anger management; restorative justice "
     "programmes.",
     [(r"custodial|recidivism|sentenc", 8), (r"behaviour modification|token econom", 7), (r"anger management", 8), (r"restorative justice", 8)]),
    ("4.3.10a", "add-describing", "Describing addiction and risk factors", 17,
     "Describing addiction: physical and psychological dependence, tolerance and withdrawal syndrome. Risk factors in the development of addiction: genetic "
     "vulnerability, stress, personality, family influences and peers.",
     [(r"dependence|tolerance|withdrawal", 7), (r"risk factor|genetic vulnerab|peer|family influence|personality", 5)]),
    ("4.3.10b", "add-explanations", "Explanations of nicotine and gambling addiction", 17,
     "Explanations for nicotine addiction: brain neurochemistry including the role of dopamine, and learning theory as applied to smoking behaviour, "
     "including reference to cue reactivity. Explanations for gambling addiction: learning theory (partial and variable reinforcement) and cognitive "
     "theory (cognitive bias).",
     [(r"nicotine|smok", 7), (r"gambl", 7), (r"dopamine|cue reactivity|partial reinforcement|variable reinforcement|cognitive bias", 6)]),
    ("4.3.10c", "add-reducing", "Reducing addiction and theories of behaviour change", 17,
     "Reducing addiction: drug therapy; behavioural interventions, including aversion therapy and covert sensitisation; cognitive behaviour therapy. "
     "The application of theories of behaviour change: the theory of planned behaviour and Prochaska's six-stage model.",
     [(r"aversion therapy|covert sensiti|drug therap|cognitive behaviour|\bcbt\b|methadone|nicotine replacement", 7), (r"planned behaviour|prochaska|stages of change", 8)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": kw, "papers": s["papers"],
                   "order": i, "option": s.get("option"), "group": s["group"], "rps": []})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
