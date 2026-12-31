"""Fuller revision notes for 7182 Paper 2 (approaches, biopsychology, research methods), aimed at exam answers (merged by build.py)."""
from gen.model import Note

W = "How to word it for the marks"
K = "Key content"
E = "Evaluation points (AO3)"

NOTES = [
    Note("origins-learning", [
        (K, [
            "<b>Wundt</b> (1879, Leipzig): first psychology lab; <b>introspection</b> – trained observers reported their conscious experience of standardised stimuli; aimed to break experience into structures (structuralism). Seen as the start of scientific psychology.",
            "Scientific approach: from the 1900s behaviourists rejected introspection; the cognitive revolution (1950s) and biological approach used the scientific method; today empirical, objective, controlled research.",
            "<b>Behaviourist approach</b>: only observable behaviour should be studied; humans are born a blank slate; basic learning processes are the same in all species (lab animals used).",
            "<b>Classical conditioning</b> (Pavlov): UCS (food) → UCR (salivation); NS (bell) paired with UCS → CS → CR. Timing matters; extinction, spontaneous recovery, stimulus generalisation.",
            "<b>Operant conditioning</b> (Skinner box): positive reinforcement (reward), negative reinforcement (removing something unpleasant), punishment (unpleasant consequence). Schedules of reinforcement.",
            "<b>Social learning theory</b> (Bandura): observational learning, imitation, identification with role models, <b>vicarious reinforcement</b>, mediational processes – <b>attention, retention, motor reproduction, motivation</b>. Bandura et al. (1961) Bobo doll: children who saw an aggressive model were more aggressive.",
        ]),
        (E, [
            "Behaviourism: scientific credibility (controlled lab experiments); real-world application (token economies, SD); but environmental determinism and use of animals limit generalisation.",
            "SLT: recognises cognitive factors (mediational processes) so explains more than behaviourism; but relies on lab studies with demand characteristics (Bobo doll designed to be hit) and underplays biological factors (testosterone).",
            "Wundt: some aspects were scientific (standardised instructions), but introspection is subjective, so not replicable.",
        ]),
        (W, [
            "Outline the mediational processes in order and say which two relate to <b>learning</b> the behaviour (attention, retention) and which two to <b>performing</b> it (motor reproduction, motivation).",
            "When applying conditioning to a scenario, label every term from the scenario: 'the dentist's drill (NS) was paired with pain (UCS)…'.",
        ]),
    ], keys=[("Introspection", "Examining one's own conscious thoughts and feelings."), ("Vicarious reinforcement", "Learning through seeing another person rewarded."),
             ("Negative reinforcement", "Behaviour is strengthened because it removes an unpleasant consequence.")],
       mistakes=["Calling negative reinforcement punishment.", "Writing about Bandura without the mediational processes when the question asks for them."]),

    Note("cognitive-biological", [
        (K, [
            "<b>Cognitive approach</b>: studies internal mental processes indirectly by making inferences; <b>schemas</b> (mental frameworks that help process information quickly but can distort); <b>theoretical and computer models</b> (information processing: input → processing → output); <b>cognitive neuroscience</b> (brain structures linked to mental processes, e.g. Tulving's PET scans of episodic and semantic memory).",
            "<b>Biological approach</b>: everything psychological is at first biological; <b>genes</b> (twin and family studies; concordance rates), <b>genotype vs phenotype</b>, <b>evolution</b> (natural selection of adaptive behaviours), biological structures and neurochemistry (e.g. low serotonin in OCD).",
        ]),
        (E, [
            "Cognitive: scientific, lab-based, applied in CBT; but machine reductionism (ignores emotion) and inferences may be weak; low ecological validity of artificial tasks.",
            "Biological: scientific methods (scans, drug trials); real-world application in drug therapies; but determinist and reductionist; causal conclusions from correlations (neurochemistry) are hard to draw.",
        ]),
        (W, [
            "Explain how cognitive psychologists use inference: 'they cannot see memory directly, so infer its structure from recall data'.",
            "Define genotype (genetic make-up) and phenotype (how genes are expressed, influenced by environment), e.g. PKU.",
        ]),
    ], keys=[("Schema", "Packet of information built from experience that helps organise and interpret information."), ("Concordance rate", "Percentage of twin pairs who both show a trait.")],
       mistakes=["Calling the cognitive approach purely biological.", "Using twin studies as if they fully separate genes from environment."]),

    Note("psychodynamic", [
        (K, [
            "<b>Freud</b>: the unconscious mind drives behaviour; tripartite personality – <b>id</b> (pleasure principle, from birth), <b>ego</b> (reality principle, ~2 years), <b>superego</b> (morality principle, ~5 years, from the same-sex parent).",
            "Defence mechanisms protect the ego from anxiety: <b>repression</b>, <b>denial</b>, <b>displacement</b>.",
            "Psychosexual stages: oral (0–1), anal (1–3), phallic (3–6, Oedipus/Electra complex), latency, genital. Unresolved conflict causes fixation (e.g. anal retentive personality).",
        ]),
        (E, [
            "Strength: explanatory power – drew attention to childhood and the unconscious; practical application in psychoanalysis.",
            "Weakness: <b>untestable / unfalsifiable</b> concepts (Popper) – pseudoscience; case studies (Little Hans) are subjective and not generalisable; psychic determinism.",
        ]),
        (W, [
            "When applying, name the defence mechanism and link to scenario behaviour.",
        ]),
    ], keys=[("Repression", "Forcing a distressing memory out of the conscious mind."), ("Displacement", "Transferring feelings onto a substitute target.")],
       mistakes=["Listing stages without the conflict or fixation for the one asked about."]),

    Note("humanistic", [
        (K, [
            "<b>Humanistic psychology</b> (Maslow, Rogers): free will, holism, subjective experience; person-centred.",
            "<b>Maslow's hierarchy of needs</b>: physiological, safety, love and belongingness, esteem, self-actualisation.",
            "<b>Rogers</b>: self-concept vs ideal self; <b>congruence</b>; <b>conditions of worth</b>; unconditional positive regard in client-centred therapy.",
            "Comparison of approaches: views on development, nature–nurture, reductionism, determinism, application.",
        ]),
        (E, [
            "Strength: not reductionist; positive approach; influenced counselling.",
            "Weakness: untestable concepts; culture bias (individualist values).",
        ]),
        (W, [
            "Compare approaches using the same debates for each.",
        ]),
    ], keys=[("Congruence", "Self-concept and ideal self are similar."), ("Conditions of worth", "Conditions a person feels they must meet to be loved.")],
       mistakes=["Describing approaches separately instead of comparing them."]),

    Note("nervous-endocrine", [
        (K, [
            "Nervous system: central (brain, spinal cord) and peripheral (somatic and autonomic: sympathetic and parasympathetic).",
            "Endocrine system: glands (pituitary – master gland, adrenal, thyroid, ovaries, testes), hormones in the bloodstream. Fight or flight: hypothalamus → sympathetic nervous system → adrenal medulla releases adrenaline → increased heart rate, breathing, dilated pupils; parasympathetic returns body to rest.",
            "Neurons: sensory, relay, motor. Synaptic transmission: action potential → vesicles release neurotransmitter → diffuses across synaptic cleft → binds to postsynaptic receptors; excitatory (increases chance of firing) and inhibitory (decreases); summation.",
        ]),
        (W, [
            "Describe fight or flight in order: hypothalamus, SNS, adrenal medulla, adrenaline, effects.",
            "Summation: 'the excitatory and inhibitory inputs are summed; if the net effect is excitatory, the postsynaptic neuron is more likely to fire'.",
        ]),
    ], keys=[("Synaptic transmission", "Process by which neurons communicate using neurotransmitters."), ("Adrenaline", "Hormone from the adrenal medulla that triggers fight or flight.")],
       mistakes=["Confusing hormones with neurotransmitters.", "Saying neurotransmitters travel in the blood."]),

    Note("localisation", [
        (K, [
            "Motor cortex (frontal lobe), somatosensory cortex (parietal), visual (occipital), auditory (temporal); language: Broca's area (speech production, left frontal), Wernicke's area (language comprehension, left temporal).",
            "Lateralisation: language usually left hemisphere; split-brain research (Sperry 1968).",
            "Plasticity: brain changes with learning (Maguire et al. 2000 – London taxi drivers' larger posterior hippocampus); functional recovery after trauma (axonal sprouting, recruitment of homologous areas).",
        ]),
        (E, [
            "Localisation: support from brain scans and case studies (Phineas Gage); but equipotentiality (Lashley) and plasticity challenge strict localisation.",
            "Split-brain: small samples; controlled procedures.",
        ]),
        (W, [
            "Name areas with function and lobe.",
        ]),
    ], keys=[("Lateralisation", "Some functions are dominated by one hemisphere."), ("Plasticity", "The brain's ability to change through experience.")],
       mistakes=["Placing Broca's and Wernicke's areas in the wrong lobes."]),

    Note("studying-brain", [
        (K, [
            "fMRI (blood oxygen changes; good spatial resolution, poor temporal), EEG (electrical activity; good temporal, poor spatial), ERPs (EEG responses to specific stimuli), post-mortem examinations.",
        ]),
        (W, [
            "Compare techniques directly on spatial and temporal resolution, invasiveness, cost.",
        ]),
    ], keys=[("Spatial resolution", "Smallest feature a scanner can detect."), ("Temporal resolution", "How accurately a scanner measures timing of activity.")],
       mistakes=["Mixing up spatial and temporal resolution."]),

    Note("rhythms", [
        (K, [
            "Circadian (24-hour: sleep–wake cycle; Siffre's cave study), infradian (menstrual cycle; McClintock), ultradian (sleep stages).",
            "Endogenous pacemakers (suprachiasmatic nucleus, pineal gland, melatonin) and exogenous zeitgebers (light, social cues).",
        ]),
        (W, [
            "Explain how SCN, pineal gland and melatonin interact with light.",
        ]),
    ], keys=[("Zeitgeber", "External cue that resets the body clock."), ("Endogenous pacemaker", "Internal mechanism that governs a biological rhythm.")],
       mistakes=["Confusing infradian and ultradian rhythms."]),

    Note("rm-methods", [
        (K, [
            "Experiments: lab, field, natural, quasi. Observations: naturalistic, controlled, covert, overt, participant, non-participant. Self-report: questionnaires and interviews. Correlations. Case studies. Content analysis.",
        ]),
        (W, [
            "Identify the method and give a reason from the stem.",
        ]),
    ], keys=[("Quasi-experiment", "IV is a naturally existing difference between people.")],
       mistakes=["Confusing natural and quasi experiments."]),

    Note("rm-design", [
        (K, [
            "Aims, hypotheses (directional, non-directional), variables (operationalised IV and DV), extraneous and confounding variables, control, sampling (random, systematic, stratified, opportunity, volunteer), experimental designs (independent groups, repeated measures, matched pairs), pilot studies, ethics (BPS code).",
        ]),
        (W, [
            "Operationalise variables with numbers and units.",
            "Distinguish randomisation (allocation) from random sampling.",
        ]),
    ], keys=[("Operationalisation", "Defining variables so they can be measured.")],
       mistakes=["Confusing randomisation with random sampling."]),

    Note("rm-data", [
        (K, [
            "Quantitative and qualitative data; primary and secondary; meta-analysis; measures of central tendency and dispersion; graphs; distributions.",
        ]),
        (W, [
            "Choose the appropriate measure and justify it.",
        ]),
    ], keys=[("Standard deviation", "Spread of data around the mean.")],
       mistakes=["Using the mean with skewed data without comment."]),

    Note("rm-inferential", [
        (K, [
            "Sign test; choosing tests (difference/correlation, design, level of data); levels of significance (p ≤ 0.05); Type I and Type II errors.",
        ]),
        (W, [
            "Justify a test with three reasons.",
        ]),
    ], keys=[("Type I error", "Rejecting a true null hypothesis.")],
       mistakes=["Confusing Type I and Type II errors."]),

    Note("rm-science", [
        (K, [
            "Features of science: empirical method, objectivity, replicability, falsifiability, theory construction, paradigms (Kuhn). Peer review. Reporting: abstract, introduction, method, results, discussion, references.",
        ]),
        (W, [
            "Explain why each feature matters.",
        ]),
    ], keys=[("Falsifiability", "A theory can be proven false.")],
       mistakes=["Describing features without explaining them."]),
]
