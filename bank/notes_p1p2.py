"""Revision notes and quick checks for Papers 1 and 2.  Quick checks are written with the right answer first;
build.py spreads the answer letters evenly."""
from gen.model import Note, M


def N(topic, sections, keys, mistakes):
    return Note(topic, sections, keys=keys, mistakes=mistakes)


NOTES = [
    N("conformity", [
        ("Types and explanations", ["<b>Compliance</b>: public agreement, private disagreement; temporary. <b>Identification</b>: conform to a group we value. "
                                    "<b>Internalisation</b>: genuine acceptance; permanent (Kelman).",
                                    "<b>Normative social influence</b>: the need to be liked (emotional). <b>Informational social influence</b>: the need to be right, "
                                    "most likely when the situation is ambiguous or new (Deutsch and Gerard)."]),
        ("Asch and Zimbardo", ["Asch (1951): 123 American male students judged line lengths with confederates; 36.8% conformity on critical trials; 25% never conformed.",
                               "Variables: group size (3 confederates enough), unanimity (a dissenter cut conformity to 5.5%), task difficulty (harder task = more conformity).",
                               "Zimbardo (1973): Stanford prison experiment; guards became brutal within days; stopped after 6 days - powerful situational roles.",
                               "Evaluation: Asch was a 'child of its time' (McCarthyism); artificial tasks; Zimbardo - demand characteristics, ethics, only a third of guards brutal."]),
    ], [("NSI", "Conforming to be liked or accepted"), ("ISI", "Conforming to be right when unsure")],
       ["Confusing identification with internalisation.", "Describing Asch's procedure without the findings and variables."]),
    N("obedience", [
        ("Milgram and situational variables", ["Milgram (1963): 40 men; 65% gave the maximum 450V shock; all went to 300V.",
                                               "Proximity (teacher and learner in the same room: 40%; touch: 30%), location (run-down office: 47.5%), uniform (ordinary person: 20%)."]),
        ("Explanations", ["<b>Agentic state</b>: acting on behalf of an authority; shift from the autonomous state; binding factors.",
                          "<b>Legitimacy of authority</b>: we obey those higher in a social hierarchy; destructive authority.",
                          "<b>Authoritarian Personality</b> (Adorno): F-scale; harsh upbringing; respect for authority, contempt for inferiors.",
                          "Evaluation: Hofling's nurses (21/22 obeyed) vs Rank and Jacobson (16/18 refused); situational vs dispositional debate."]),
    ], [("Agentic state", "Seeing oneself as an instrument of another's will"), ("F-scale", "Adorno's measure of fascist/authoritarian tendencies")],
       ["Forgetting to link situational variables to percentages.", "Treating agentic state and legitimacy as the same idea."]),
    N("resistance", [
        ("Social support and locus of control", ["Social support: a dissenter breaks unanimity and models independence (Asch 5.5%; Milgram disobedient peers 10%).",
                                                  "Locus of control (Rotter): internals take responsibility and resist more; externals attribute events to luck or fate.",
                                                  "Evaluation: Holland - 37% of internals refused in Milgram-style procedure vs 23% of externals; Twenge - people have become more external yet more resistant."]),
    ], [("Internal locus", "Belief that outcomes depend on our own actions")], ["Not explaining <i>how</i> the factor helps resistance."]),
    N("minority-influence", [
        ("Minority influence", ["Consistency (synchronic and diachronic), commitment (augmentation principle), flexibility (Nemeth).",
                                "Moscovici: blue slides - a consistent minority produced 8.42% green answers; inconsistent 1.25%."]),
        ("Social change", ["Drawing attention, consistency, deeper processing, augmentation, snowball effect, social cryptomnesia - e.g. suffragettes.",
                           "Majority influence also creates change: social norms interventions (e.g. reducing drink-driving)."]),
    ], [("Snowball effect", "The minority view gains momentum until it becomes the majority view")],
       ["Writing about majority influence when asked about minority influence."]),
    N("msm", [
        ("Multi-store model", ["Sensory register → (attention) → STM → (rehearsal) → LTM; retrieval brings information back.",
                               "STM: acoustic coding (Baddeley), capacity 7±2 (Miller) or about 4 chunks (Cowan), duration about 18-30 seconds (Peterson and Peterson).",
                               "LTM: semantic coding, unlimited capacity, lifetime duration (Bahrick: 90% recognition after 15 years)."]),
        ("Types of LTM", ["Episodic (events, time-stamped), semantic (facts), procedural (skills) - Tulving.",
                          "Evidence: HM and Clive Wearing lost episodic memory but kept procedural; brain scans show different areas."]),
    ], [("Coding", "The form in which information is stored"), ("Capacity", "How much a store holds")],
       ["Calling STM 'unlimited'.", "Evaluating with artificial lab tasks without saying why that matters."]),
    N("wmm", [
        ("Working memory model", ["Baddeley and Hitch (1974): central executive, phonological loop (store + articulatory process), visuo-spatial sketchpad "
                                  "(visual cache + inner scribe), episodic buffer (added 2000).",
                                  "Evidence: KF (verbal STM impaired, visual intact); dual-task performance; word length effect."]),
    ], [("Central executive", "Directs attention; limited capacity")], ["Saying the episodic buffer stores episodic LTM."]),
    N("forgetting", [
        ("Interference and retrieval failure", ["Proactive: old disrupts new; retroactive: new disrupts old (McGeoch and McDonald - similarity).",
                                                "Retrieval failure: cues absent (encoding specificity). Context-dependent (Godden and Baddeley divers) and state-dependent (Carter and Cassaday)."]),
    ], [("Encoding specificity", "Cues present at encoding help retrieval")], ["Mixing up proactive and retroactive interference."]),
    N("eyewitness", [
        ("Factors", ["Leading questions: Loftus and Palmer - 'smashed' 40.5 mph vs 'contacted' 31.8 mph; response bias vs substitution.",
                     "Post-event discussion: Gabbert et al. - 71% reported information they had not seen.",
                     "Anxiety: weapon focus (Johnson and Scott: 49% vs 33%) vs Yuille and Cutshall's real robbery (high accuracy)."]),
        ("Cognitive interview", ["Report everything, reinstate context, reverse order, change perspective (Fisher and Geiselman).",
                                 "Kohnken: 41% more correct information, but more incorrect too; time and training needed."]),
    ], [("Weapon focus", "Attention on a weapon reduces memory of the face")], ["Forgetting that anxiety can improve recall (Yerkes-Dodson)."]),
    N("caregiver-infant", [
        ("Interactions", ["Reciprocity (turn-taking, alert phases) and interactional synchrony (mirroring; Meltzoff and Moore - imitation at 2-3 weeks).",
                          "Isabella et al.: high synchrony linked to better attachment quality."]),
        ("Stages and fathers", ["Schaffer and Emerson (1964): 60 Glasgow babies; asocial, indiscriminate, specific (7 months), multiple attachments.",
                                "Fathers: 3% first attachment to father alone; Grossmann - play; Field - primary caregiving fathers behave like mothers."]),
    ], [("Interactional synchrony", "Caregiver and infant reflect each other's actions")], ["Listing stages without ages or key behaviours."]),
    N("attachment-explanations", [
        ("Animal studies", ["Lorenz: goslings imprinted on the first moving object (critical period); sexual imprinting.",
                            "Harlow: monkeys preferred the cloth mother (contact comfort); maternal deprivation had lasting effects."]),
        ("Explanations", ["Learning theory: classical conditioning (food → caregiver) and operant conditioning (drive reduction).",
                          "Bowlby: innate, monotropy, social releasers, critical period, internal working model."]),
    ], [("Monotropy", "One special attachment, more important than others")], ["Using Harlow to support learning theory (it challenges it)."]),
    N("strange-situation", [
        ("The Strange Situation", ["Ainsworth: 8 episodes; measures proximity seeking, exploration, stranger and separation anxiety, reunion.",
                                   "Types: secure (B, 60-75%), insecure-avoidant (A, 20-25%), insecure-resistant (C, 3%); disorganised added later."]),
        ("Culture", ["Van IJzendoorn and Kroonenberg: secure most common everywhere; more variation within than between countries.",
                     "Evaluation: imposed etic; countries are not cultures; large samples."]),
    ], [("Secure base", "Using the caregiver as a base to explore from")], ["Mixing up avoidant and resistant behaviour on reunion."]),
    N("deprivation", [
        ("Maternal deprivation", ["Bowlby: prolonged separation in the critical period (before 2½) harms intellectual and emotional development.",
                                  "44 thieves: 14 affectionless psychopaths, 12 had prolonged early separation. Criticised for bias and confounding."]),
        ("Institutionalisation", ["Rutter's ERA: adopted after 6 months - disinhibited attachment, lower IQ. Zeanah: 19% securely attached in institutions."]),
    ], [("Disinhibited attachment", "Equally friendly to strangers and familiar people")], ["Confusing deprivation (loss) with privation (never formed)."]),
    N("later-relationships", [
        ("Internal working model", ["Early attachments create a template affecting childhood and adult relationships, including parenting.",
                                    "Hazan and Shaver's Love Quiz: secure adults had happier, longer relationships."]),
    ], [("IWM", "Mental representation of relationships from early attachment")], ["Treating correlations as causation."]),
    N("abnormality", [
        ("Definitions", ["Statistical infrequency; deviation from social norms; failure to function adequately (Rosenhan and Seligman's signs); "
                         "deviation from ideal mental health (Jahoda's criteria)."]),
        ("Evaluation", ["Each has limits: rare behaviours can be desirable (high IQ); cultural relativism; subjective judgements; ideal mental health too demanding."]),
    ], [("Cultural relativism", "Norms differ between cultures")], ["Giving a definition without an example."]),
    N("phobias", [
        ("Characteristics and explanation", ["Behavioural (avoidance, panic), emotional (anxiety), cognitive (selective attention, irrational beliefs).",
                                             "Two-process model (Mowrer): acquired by classical conditioning (Little Albert), maintained by operant (negative reinforcement)."]),
        ("Treatments", ["Systematic desensitisation: hierarchy + relaxation + reciprocal inhibition. Flooding: immediate exposure, extinction.",
                        "SD suits most; flooding is quick but traumatic."]),
    ], [("Negative reinforcement", "Avoiding something unpleasant strengthens behaviour")], ["Forgetting the maintenance (operant) half of the model."]),
    N("depression", [
        ("Cognitive approach", ["Beck: faulty information processing, negative self-schemas, negative triad.", "Ellis: ABC model; irrational beliefs ('musturbation')."]),
        ("CBT", ["Identify and challenge irrational thoughts; homework; REBT disputing. March et al.: CBT as effective as drugs; combination best."]),
    ], [("Negative triad", "Self, world and future seen negatively")], ["Describing CBT without saying how it targets cognitions."]),
    N("ocd", [
        ("Biological approach", ["Genetic: SERT, COMT; polygenic; twin concordance 68% vs 31%.", "Neural: low serotonin; worry circuit; parahippocampal gyrus.",
                                 "Drug therapy: SSRIs (reuptake inhibition), tricyclics, SNRIs."]),
    ], [("SSRI", "Selective serotonin reuptake inhibitor")], ["Ignoring diathesis-stress when evaluating genetics."]),
    N("origins-learning", [
        ("Origins", ["Wundt (1879, Leipzig): introspection; standardised conditions; structuralism. Later behaviourists rejected introspection as unscientific."]),
        ("Learning approaches", ["Behaviourism: classical (Pavlov) and operant conditioning (Skinner: reinforcement, punishment).",
                                 "Social learning theory (Bandura): imitation, identification, modelling, vicarious reinforcement, mediational processes (attention, retention, reproduction, motivation)."]),
    ], [("Vicarious reinforcement", "Learning through seeing others rewarded")], ["Leaving out mediational processes in SLT."]),
    N("cognitive-biological", [
        ("Cognitive", ["Internal mental processes studied by inference; schemas; theoretical and computer models; cognitive neuroscience."]),
        ("Biological", ["Behaviour has a physical basis: genes, neurochemistry, brain structures, evolution; genotype vs phenotype; twin studies."]),
    ], [("Inference", "Drawing conclusions about mental processes from behaviour")], ["Calling cognitive neuroscience a separate approach."]),
    N("psychodynamic", [
        ("Freud", ["Unconscious; Id, Ego, Superego; defence mechanisms (repression, denial, displacement); psychosexual stages; fixation; Oedipus complex."]),
    ], [("Repression", "Forcing a distressing memory out of consciousness")], ["Evaluating with only 'unfalsifiable'."]),
    N("humanistic", [
        ("Humanistic psychology", ["Free will; Maslow's hierarchy and self-actualisation; Rogers: congruence, conditions of worth, client-centred therapy."]),
        ("Comparing approaches", ["Compare on determinism, reductionism, nature-nurture, methods and applications."]),
    ], [("Self-actualisation", "Reaching one's full potential")], ["Comparisons that just describe each approach in turn."]),
    N("nervous-endocrine", [
        ("Nervous system", ["CNS (brain, spinal cord) and PNS (somatic, autonomic: sympathetic and parasympathetic).",
                            "Neurons: sensory, relay, motor; synaptic transmission; excitation and inhibition; summation."]),
        ("Endocrine", ["Glands release hormones into blood: pituitary (master gland), adrenal (adrenaline). Fight-or-flight via the sympathomedullary pathway."]),
    ], [("Synaptic transmission", "Chemical signal across the synapse")], ["Saying hormones travel through nerves."]),
    N("localisation", [
        ("Localisation", ["Motor (frontal), somatosensory (parietal), visual (occipital), auditory (temporal), Broca's (speech production), Wernicke's (comprehension)."]),
        ("Lateralisation and plasticity", ["Split-brain (Sperry): language in the left hemisphere. Plasticity: Maguire's taxi drivers. Functional recovery: axonal sprouting, recruitment of homologous areas."]),
    ], [("Plasticity", "The brain's ability to change through experience")], ["Mixing up Broca's and Wernicke's areas."]),
    N("studying-brain", [
        ("Methods", ["fMRI: blood oxygen, good spatial resolution. EEG: electrical activity, excellent temporal resolution. ERPs: EEG responses to a specific stimulus, averaged.",
                     "Post-mortems: detailed, but causation unclear."]),
    ], [("Temporal resolution", "How precisely a method shows when activity happens")], ["Calling EEG good for locating deep structures."]),
    N("rhythms", [
        ("Biological rhythms", ["Circadian (sleep/wake; Siffre), infradian (menstrual cycle; McClintock), ultradian (sleep stages).",
                                "Endogenous pacemakers (SCN, pineal gland, melatonin) and exogenous zeitgebers (light, social cues)."]),
    ], [("Zeitgeber", "External cue that resets a body clock")], ["Using animal research without noting generalisation issues."]),
    N("rm-methods", [
        ("Methods", ["Experiments: lab, field, natural, quasi. Observation: naturalistic/controlled, covert/overt, participant/non-participant.",
                     "Self-report: questionnaires (open/closed) and interviews (structured/unstructured). Correlations: co-variables, no cause. Content analysis; case studies."]),
    ], [("Quasi-experiment", "IV is a difference between people, e.g. age")], ["Confusing natural with quasi experiments."]),
    N("rm-design", [
        ("Design", ["Aims and hypotheses (directional/non-directional); IV, DV, operationalisation; extraneous and confounding variables.",
                    "Designs: independent groups, repeated measures, matched pairs. Sampling: random, systematic, stratified, opportunity, volunteer.",
                    "Controls: randomisation, standardisation, counterbalancing. Ethics (BPS): consent, deception, protection from harm, withdrawal, confidentiality."]),
    ], [("Operationalise", "Define a variable so it can be measured")], ["Hypotheses that do not operationalise both variables."]),
    N("rm-data", [
        ("Data handling", ["Quantitative/qualitative; primary/secondary; meta-analysis.", "Mean, median, mode; range, standard deviation; normal and skewed distributions.",
                           "Graphs: bar charts (discrete), histograms (continuous), scattergrams (correlations), line graphs."]),
    ], [("Positive skew", "Mean > median > mode; tail to the right")], ["Rounding errors - read the question for decimal places or significant figures."]),
    N("rm-inferential", [
        ("Inferential testing", ["Sign test: count + and - signs; ignore no change; S = less frequent sign; significant if S ≤ critical value.",
                                 "Choosing a test: difference or correlation; related or unrelated design; level of measurement (nominal, ordinal, interval).",
                                 "p ≤ 0.05 usual; Type I error (false positive), Type II error (false negative)."]),
    ], [("Type I error", "Rejecting a null hypothesis that is true")], ["Forgetting to exclude 'no change' scores from N in the sign test."]),
    N("rm-science", [
        ("Science and reporting", ["Features of science: empirical method, objectivity, replicability, falsifiability, theory construction, paradigm shifts (Kuhn).",
                                   "Report sections: abstract, introduction, method, results, discussion, referencing.",
                                   "Reliability (test-retest, inter-observer) and validity (face, concurrent, ecological, temporal)."]),
    ], [("Falsifiability", "A theory can be shown to be false")], ["Mixing up reliability and validity."]),
]

MCQS = [
    M("Q-SI-1", "conformity", "Which type of conformity involves a change in both public behaviour and private beliefs?", ["Internalisation", "Compliance", "Identification only", "Obedience"], "A", 1, "Internalisation is genuine acceptance."),
    M("Q-SI-2", "conformity", "In Asch's study, what effect did a dissenting confederate have?", ["Conformity fell sharply", "Conformity rose", "No effect", "Conformity doubled"], "A", 1, "It fell to about 5.5%."),
    M("Q-SI-3", "obedience", "In Milgram's original study, what percentage went to 450V?", ["65%", "100%", "35%", "12.5%"], "A", 1, "65% obeyed fully."),
    M("Q-SI-4", "obedience", "Which explanation of obedience is dispositional?", ["The Authoritarian Personality", "Agentic state", "Legitimacy of authority", "Proximity"], "A", 2, "It concerns personality, not the situation."),
    M("Q-SI-5", "resistance", "People with an internal locus of control are more likely to", ["resist social influence", "obey authority", "conform to majorities", "be externally motivated"], "A", 1, "They take responsibility for their actions."),
    M("Q-SI-6", "minority-influence", "The augmentation principle relates to which feature of minority influence?", ["Commitment", "Flexibility", "Group size", "Unanimity"], "A", 2, "Personal sacrifice signals commitment."),
    M("Q-MEM-1", "msm", "What is the typical duration of STM without rehearsal?", ["About 18-30 seconds", "Less than 1 second", "About 5 minutes", "Unlimited"], "A", 1, "Peterson and Peterson."),
    M("Q-MEM-2", "msm", "Knowing how to swim is an example of", ["procedural memory", "episodic memory", "semantic memory", "sensory memory"], "A", 1, "A skill."),
    M("Q-MEM-3", "wmm", "Which component of working memory holds visual and spatial information?", ["Visuo-spatial sketchpad", "Phonological loop", "Episodic buffer", "Central executive"], "A", 1, "Inner scribe and visual cache."),
    M("Q-MEM-4", "forgetting", "Forgetting your old address after learning a new one is", ["retroactive interference", "proactive interference", "retrieval failure", "decay"], "A", 2, "New learning disrupts old."),
    M("Q-MEM-5", "eyewitness", "Which technique is part of the cognitive interview?", ["Reinstating the context", "Asking leading questions", "Hypnosis", "Line-ups"], "A", 1, "Context reinstatement uses cues."),
    M("Q-MEM-6", "eyewitness", "In Loftus and Palmer, which verb produced the highest speed estimates?", ["Smashed", "Contacted", "Hit", "Bumped"], "A", 1, "40.5 mph."),
    M("Q-ATT-1", "caregiver-infant", "At what stage do infants show stranger anxiety, according to Schaffer?", ["Specific attachment", "Asocial", "Indiscriminate", "Pre-attachment"], "A", 1, "From about 7 months."),
    M("Q-ATT-2", "attachment-explanations", "Harlow's research showed that monkeys preferred", ["contact comfort", "food", "wire mothers", "other infants"], "A", 1, "The cloth mother."),
    M("Q-ATT-3", "strange-situation", "Which attachment type shows little distress at separation and avoids the caregiver on reunion?", ["Insecure-avoidant", "Secure", "Insecure-resistant", "Disorganised"], "A", 1, "Type A."),
    M("Q-ATT-4", "strange-situation", "Van IJzendoorn found the most variation", ["within countries", "between countries", "between continents", "in Japan only"], "A", 2, "1.5 times more within."),
    M("Q-ATT-5", "deprivation", "Rutter found lasting effects mainly in orphans adopted", ["after 6 months", "before 6 months", "at birth", "after 10 years only"], "A", 2, "Disinhibited attachment."),
    M("Q-ATT-6", "later-relationships", "Hazan and Shaver gathered data using", ["a 'love quiz' questionnaire", "the Strange Situation", "brain scans", "a field experiment"], "A", 1, "Newspaper questionnaire."),
    M("Q-PSY-1", "abnormality", "Which definition is criticised for cultural relativism?", ["Deviation from social norms", "Statistical infrequency", "Failure to function adequately", "None of them"], "A", 2, "Norms differ between cultures."),
    M("Q-PSY-2", "phobias", "In the two-process model, a phobia is maintained by", ["operant conditioning", "classical conditioning", "social learning", "genes"], "A", 1, "Avoidance is negatively reinforced."),
    M("Q-PSY-3", "phobias", "Systematic desensitisation relies on", ["reciprocal inhibition", "flooding", "drugs", "punishment"], "A", 2, "Relaxation and fear cannot coexist."),
    M("Q-PSY-4", "depression", "Beck's negative triad includes negative views of the self, the world and", ["the future", "the past", "parents", "society only"], "A", 1, "Self, world, future."),
    M("Q-PSY-5", "ocd", "SSRIs work by", ["preventing reuptake of serotonin", "blocking dopamine", "increasing GABA", "reducing adrenaline"], "A", 1, "More serotonin in the synapse."),
    M("Q-APP-1", "origins-learning", "Wundt's main method was", ["introspection", "brain scanning", "conditioning", "case studies"], "A", 1, "Systematic self-observation."),
    M("Q-APP-2", "origins-learning", "Learning by watching another person rewarded is", ["vicarious reinforcement", "negative reinforcement", "punishment", "extinction"], "A", 1, "SLT concept."),
    M("Q-APP-3", "cognitive-biological", "A child calling every animal 'dog' shows the use of a", ["schema", "defence mechanism", "zeitgeber", "phenotype"], "A", 1, "Mental framework."),
    M("Q-APP-4", "psychodynamic", "Which part of the personality operates on the pleasure principle?", ["Id", "Ego", "Superego", "Self"], "A", 1, "Demands immediate gratification."),
    M("Q-APP-5", "humanistic", "The gap between the self-concept and the ideal self is", ["incongruence", "congruence", "self-actualisation", "repression"], "A", 2, "Rogers."),
    M("Q-BIO-1", "nervous-endocrine", "Which division of the nervous system controls fight-or-flight?", ["Sympathetic", "Parasympathetic", "Somatic", "Central"], "A", 1, "Arousal."),
    M("Q-BIO-2", "nervous-endocrine", "Which neurons carry messages from the CNS to effectors?", ["Motor neurons", "Sensory neurons", "Relay neurons", "Mirror neurons"], "A", 1, "Motor neurons."),
    M("Q-BIO-3", "localisation", "Damage to Wernicke's area typically causes", ["fluent but meaningless speech", "slow laboured speech", "blindness", "paralysis"], "A", 2, "Comprehension problems."),
    M("Q-BIO-4", "studying-brain", "Which method has the best temporal resolution?", ["EEG", "fMRI", "Post-mortem", "Case study"], "A", 2, "Milliseconds."),
    M("Q-BIO-5", "rhythms", "The menstrual cycle is an example of a(n)", ["infradian rhythm", "circadian rhythm", "ultradian rhythm", "zeitgeber"], "A", 1, "Longer than a day."),
    M("Q-BIO-6", "rhythms", "The main endogenous pacemaker is the", ["suprachiasmatic nucleus", "amygdala", "Broca's area", "pituitary gland"], "A", 1, "In the hypothalamus."),
    M("Q-RM-1", "rm-methods", "An experiment where the IV is a difference between people (e.g. age) is a", ["quasi-experiment", "laboratory experiment", "field experiment", "natural experiment"], "A", 2, "The IV is not manipulated and is a characteristic of people."),
    M("Q-RM-2", "rm-design", "Which design controls participant variables but risks order effects?", ["Repeated measures", "Independent groups", "Matched pairs", "Naturalistic"], "A", 1, "Same people in both conditions."),
    M("Q-RM-3", "rm-design", "Selecting every 10th name from a list is", ["systematic sampling", "random sampling", "opportunity sampling", "stratified sampling"], "A", 1, "Nth item."),
    M("Q-RM-4", "rm-data", "Which measure of dispersion uses every score?", ["Standard deviation", "Range", "Mode", "Median"], "A", 2, "Spread around the mean."),
    M("Q-RM-5", "rm-data", "In a negatively skewed distribution", ["the mean is lower than the median", "the mean is higher than the mode", "all averages are equal", "the tail is on the right"], "A", 3, "Tail to the left pulls the mean down."),
    M("Q-RM-6", "rm-inferential", "Which test is used for a correlation with ordinal data?", ["Spearman's rho", "Chi-squared", "Mann-Whitney", "Related t-test"], "A", 2, "Relationship, ordinal."),
    M("Q-RM-7", "rm-inferential", "A Type II error is", ["accepting a false null hypothesis", "rejecting a true null hypothesis", "using the wrong test", "a sampling error"], "A", 2, "False negative."),
    M("Q-RM-8", "rm-science", "Assessing whether a test measures what it appears to measure 'at a glance' is", ["face validity", "concurrent validity", "test-retest reliability", "temporal validity"], "A", 1, "Face validity."),
    M("Q-RM-9", "rm-science", "Which section of a report summarises the whole study?", ["Abstract", "Introduction", "Discussion", "Method"], "A", 1, "Brief summary at the start."),
]
