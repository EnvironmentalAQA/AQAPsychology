"""Fuller notes for Paper 3 options: schizophrenia, eating behaviour, stress, aggression, forensic, addiction (merged by build.py)."""
from gen.model import Note

K = "Key content"
E = "Evaluation points (AO3)"
W = "How to word it for the marks"

NOTES = [
    Note("scz-classification", [
        (K, [
            "<b>Positive symptoms</b> (additional experiences): hallucinations, delusions. <b>Negative symptoms</b> (loss of usual abilities): avolition, speech poverty (alogia).",
            "Diagnosis: DSM-5 requires one positive symptom; ICD-11 two or more negative symptoms possible.",
            "Reliability and validity issues: <b>co-morbidity</b> (depression, substance abuse), <b>symptom overlap</b> (bipolar disorder), <b>culture bias</b> (African-Caribbean men in the UK over-diagnosed), <b>gender bias</b> (men diagnosed more; women function better – Cotton et al. 2009).",
            "Cheniaux et al. (2009): inter-rater reliability of diagnosis was poor (of 100 patients one psychiatrist diagnosed 26 using DSM and the other 13; using ICD they diagnosed 44 and 24).",
        ]),
        (W, [
            "Define reliability and validity, then give specific research evidence for each problem.",
        ]),
    ], keys=[("Avolition", "Loss of motivation."), ("Co-morbidity", "Two or more conditions occurring together.")],
       mistakes=["Confusing positive and negative symptoms."]),

    Note("scz-explanations", [
        (K, [
            "<b>Genetic</b>: Gottesman (1991) – 48% concordance for MZ twins, 17% DZ; polygenic.",
            "<b>Dopamine hypothesis</b>: hyperdopaminergia in subcortical areas (positive symptoms) and hypodopaminergia in the prefrontal cortex (negative symptoms).",
            "<b>Neural correlates</b>: ventral striatum (avolition), superior temporal gyrus (hallucinations).",
            "<b>Family dysfunction</b>: double-bind theory (Bateson), expressed emotion, schizophrenogenic mother.",
            "<b>Cognitive</b>: dysfunctional thought processing – metarepresentation (Frith) and central control.",
            "<b>Diathesis–stress model</b>: genetic vulnerability plus stressor (Tienari et al. 2004).",
        ]),
        (E, [
            "Genetic: strong evidence but environment shared; not 100% concordance.",
            "Dopamine: antipsychotics support it; correlation does not prove cause.",
            "Family: blames parents; retrospective.",
        ]),
        (W, [
            "Read the question carefully and use the explanation asked for – examiners noted many used family dysfunction or dopamine when another theory was needed.",
        ]),
    ], keys=[("Expressed emotion", "Level of criticism, hostility and over-involvement in a family."), ("Metarepresentation", "Ability to reflect on thoughts and behaviour.")],
       mistakes=["Using the wrong theory for the question.", "Stating that metarepresentation and central coherence are the same."]),

    Note("scz-treatments", [
        (K, [
            "<b>Typical antipsychotics</b> (chlorpromazine) are dopamine antagonists; <b>atypical</b> (clozapine, risperidone) act on dopamine, serotonin and glutamate.",
            "<b>CBT</b>: challenge delusions; normalisation.",
            "<b>Family therapy</b>: reduce expressed emotion.",
            "<b>Token economies</b>: reinforce desirable behaviour in institutions.",
            "<b>Interactionist approach</b>: combined treatments.",
        ]),
        (E, [
            "Drugs effective (Thornley et al. 2003) but side effects (tardive dyskinesia).",
            "CBT: modest effect (Jauhar et al. 2014).",
        ]),
        (W, [
            "Explain how each treatment works, not just what it is.",
        ]),
    ], keys=[("Tardive dyskinesia", "Involuntary movements caused by long-term antipsychotic use.")],
       mistakes=["Naming drugs without explaining their action."]),

    Note("eat-control", [
        (K, [
            "Evolutionary explanations of food preferences: sweet and fatty foods, bitter taste aversion, <b>neophobia</b> (fear of new foods), <b>taste aversion</b> (learned avoidance after illness – Garcia 1955).",
            "Learning: classical conditioning, social learning (parents, peers, media), culture.",
            "Neural and hormonal control: hypothalamus (lateral – hunger; ventromedial – satiety), <b>ghrelin</b> (hunger), <b>leptin</b> (satiety).",
        ]),
        (W, [
            "Define neophobia and taste aversion distinctly with clear examples.",
        ]),
    ], keys=[("Neophobia", "Fear of new foods."), ("Leptin", "Hormone that signals satiety.")],
       mistakes=["Getting neophobia and taste aversion the wrong way round."]),

    Note("eat-anorexia", [
        (K, [
            "Biological: genetic (twin studies), neural (serotonin, dopamine).",
            "Family systems theory (enmeshment, autonomy, control), social learning (modelling, media), cognitive (distortions, irrational beliefs).",
        ]),
        (W, [
            "Explain each factor with research support.",
        ]),
    ], keys=[("Enmeshment", "Family members overly involved with each other.")],
       mistakes=["Describing anorexia without explanations."]),

    Note("eat-obesity", [
        (K, [
            "Biological (genes, neural), psychological (restraint theory, disinhibition, boundary model – Herman and Polivy), success and failure of dieting.",
        ]),
        (W, [
            "Use named theories precisely.",
        ]),
    ], keys=[("Boundary model", "Hunger and satiety boundaries with a zone of biological indifference.")],
       mistakes=["Ignoring psychological explanations."]),

    Note("str-physiology", [
        (K, [
            "<b>General Adaptation Syndrome</b> (Selye): alarm, resistance, exhaustion.",
            "<b>HPA axis</b> (chronic stress): hypothalamus → CRH → pituitary → ACTH → adrenal cortex → cortisol. <b>SAM system</b> (acute stress): hypothalamus → sympathetic nervous system → adrenal medulla → adrenaline.",
            "Stress and illness: immunosuppression (Kiecolt-Glaser et al. 1984 – exam stress reduced NK cell activity), cardiovascular disorders.",
        ]),
        (W, [
            "Describe each step of the HPA axis in order.",
        ]),
    ], keys=[("Cortisol", "Hormone released during chronic stress."), ("Immunosuppression", "Weakened immune response.")],
       mistakes=["Confusing HPA and SAM pathways."]),

    Note("str-sources", [
        (K, [
            "<b>Life changes</b> (Holmes and Rahe SRRS), <b>daily hassles</b> (Kanner et al.), <b>workplace stress</b> (workload and control – Marmot et al. 1997).",
            "Measuring stress: self-report scales (SRRS, Hassles and Uplifts), physiological measures (skin conductance, cortisol).",
        ]),
        (W, [
            "Discuss validity of measures, e.g. subjectivity of self-report ratings, with examples from the stem.",
        ]),
    ], keys=[("Daily hassles", "Minor everyday stressors.")],
       mistakes=["Treating all stress measures as valid."]),

    Note("str-managing", [
        (K, [
            "Individual differences: Type A and Type B personality (Friedman and Rosenman 1959), hardiness (Kobasa: control, commitment, challenge).",
            "Managing stress: drug therapy (benzodiazepines, beta-blockers), stress inoculation therapy (Meichenbaum), biofeedback, gender differences in coping, social support.",
        ]),
        (W, [
            "Apply individual differences to scenario examples (fitness, subjectivity).",
        ]),
    ], keys=[("Hardiness", "Personality type resistant to stress."), ("Stress inoculation therapy", "CBT that prepares people for stress.")],
       mistakes=["Describing treatments without evaluating them."]),

    Note("agg-biological", [
        (K, [
            "Neural: limbic system (amygdala), serotonin. Hormonal: testosterone, cortisol.",
            "Genetic: MAOA gene (warrior gene), twin studies.",
            "Ethological: innate releasing mechanisms and fixed action patterns (Lorenz, Tinbergen).",
            "Evolutionary: sexual jealousy, mate retention.",
        ]),
        (W, [
            "Explain the mechanism, not just the factor.",
        ]),
    ], keys=[("Fixed action pattern", "Innate sequence of behaviour triggered by a stimulus.")],
       mistakes=["Naming genes without explaining effects."]),

    Note("agg-social", [
        (K, [
            "Frustration-aggression hypothesis, social learning theory, deindividuation (Zimbardo).",
        ]),
        (W, [
            "Avoid writing about mediational processes when the question asks about another theory.",
        ]),
    ], keys=[("Deindividuation", "Loss of personal identity in a group.")],
       mistakes=["Writing about mediational processes when not asked."]),

    Note("agg-institutional", [
        (K, [
            "Situational and dispositional explanations of institutional aggression (prisons).",
            "Media influences: films, video games, desensitisation, disinhibition, cognitive priming.",
        ]),
        (W, [
            "Use named studies with findings.",
        ]),
    ], keys=[("Desensitisation", "Reduced response to violence through repeated exposure.")],
       mistakes=["Ignoring dispositional explanations."]),

    Note("for-profiling", [
        (K, [
            "Top-down approach (FBI organised and disorganised types), bottom-up approach (investigative psychology, geographical profiling – Canter).",
            "Measuring crime: official statistics, victim surveys, offender surveys.",
        ]),
        (W, [
            "Compare the approaches.",
        ]),
    ], keys=[("Geographical profiling", "Using crime locations to infer an offender's base.")],
       mistakes=["Writing about Eysenck when asked about profiling."]),

    Note("for-explanations", [
        (K, [
            "Biological: atavistic form (Lombroso), genetic and neural explanations.",
            "Psychological: Eysenck's theory, cognitive (moral reasoning – Kohlberg; cognitive distortions), differential association theory (Sutherland), psychodynamic.",
        ]),
        (W, [
            "Apply Kohlberg's stages accurately; avoid long description.",
        ]),
    ], keys=[("Atavistic form", "Lombroso's idea that criminals are genetic throwbacks.")],
       mistakes=["Confusing Kohlberg's stages."]),

    Note("for-dealing", [
        (K, [
            "Custodial sentencing (aims: deterrence, incapacitation, retribution, rehabilitation), recidivism, behaviour modification, anger management, restorative justice.",
        ]),
        (W, [
            "Discuss recidivism rates to evaluate custodial sentencing.",
        ]),
    ], keys=[("Recidivism", "Reoffending after punishment.")],
       mistakes=["Being unsure which material to include for custodial sentencing."]),

    Note("add-describing", [
        (K, [
            "Physical and psychological dependence, tolerance, withdrawal.",
            "Risk factors: genetic vulnerability, stress, personality, family influences, peers.",
        ]),
        (W, [
            "Define each term precisely.",
        ]),
    ], keys=[("Tolerance", "Needing more of a substance to get the same effect.")],
       mistakes=["Confusing tolerance and dependence."]),

    Note("add-explanations", [
        (K, [
            "Nicotine: brain neurochemistry (dopamine), learning theory (cue reactivity).",
            "Gambling: learning theory (partial and variable reinforcement), cognitive theory (cognitive biases).",
        ]),
        (W, [
            "Use the correct theory for the question rather than generic dopamine accounts.",
        ]),
    ], keys=[("Variable reinforcement", "Rewards given at unpredictable intervals.")],
       mistakes=["Long accounts of dopamine when a learning or cognitive explanation was asked."]),

    Note("add-reducing", [
        (K, [
            "Drug therapy, behavioural interventions (aversion therapy, covert sensitisation), CBT.",
            "Theory of planned behaviour (Ajzen) and Prochaska's six-stage model.",
        ]),
        (W, [
            "Apply treatments to the scenario.",
        ]),
    ], keys=[("Covert sensitisation", "Imagining unpleasant consequences of addiction.")],
       mistakes=["Not applying treatments to the scenario."]),
]
