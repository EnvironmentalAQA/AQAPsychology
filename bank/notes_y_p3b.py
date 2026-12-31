"""Key studies, elaborated evaluation and exam technique for Paper 3 and the thinner Paper 1/2 topics."""
from gen.model import Note

K = "Key studies and how to use them"


def N(topic, pts):
    return Note(topic, [(K, pts)])


NOTES = [
    N("free-will", [
        "Libet et al (1983): a readiness potential appeared about half a second before participants reported deciding to move – used as evidence for determinism; counter-point: participants could still 'veto' the action, and the task (flexing a wrist) is trivial.",
        "Roberts et al (2000): adolescents with a strong belief in fatalism were at greater risk of depression – shows the belief in free will has practical value even if it is an illusion.",
        "Use in essays: link to approaches – humanistic (free will), biological and behaviourist (hard determinism), psychodynamic (psychic determinism), cognitive and SLT (soft determinism).",
        "Elaboration pattern: 'This suggests... However... Therefore the most valid position is soft determinism, because it reconciles scientific causation with moral responsibility.'",
    ]),
    N("nature-nurture", [
        "Twin studies: concordance for schizophrenia about 48% in MZ twins (Gottesman) compared with about 17% in DZ – shows a genetic contribution but not full determination.",
        "Epigenetics: environment changes gene expression without altering DNA (Dutch Hunger Winter – children of starved mothers had higher rates of later health problems).",
        "Positions: nativist (Descartes – innate), empiricist (Locke – tabula rasa), interactionist (diathesis-stress; Bowlby's attachment includes both innate drive and caregiver sensitivity).",
        "Implications: nativist views risk eugenics-like conclusions; empiricist views may lead to blaming parents and environment.",
    ]),
    N("holism", [
        "Levels of explanation for OCD: social (family stress), psychological (obsessive thoughts), physical (orbitofrontal cortex), neurochemical (low serotonin).",
        "Biological reductionism: OCD as low serotonin – supported by SSRI effectiveness, but drugs only help 60–70% of patients, so other levels are needed.",
        "Environmental reductionism: behaviourism reduces behaviour to stimulus–response links – ignores cognition.",
        "Holism: humanistic psychology and Gestalt; the Stanford Prison Experiment shows situational group behaviour that could not be understood by studying individuals.",
        "Judgement: an interactionist level of explanation is most useful in practice (e.g. combining drug therapy with CBT).",
    ]),
    N("idiographic-ethics", [
        "Idiographic examples: Freud's case of Little Hans, Rogers' client-centred therapy, HM and Clive Wearing in memory.",
        "Nomothetic examples: Milgram, Asch, Sperry, the DSM classification systems, Ainsworth's attachment types.",
        "Combined: case studies (idiographic) can generate hypotheses that are then tested nomothetically.",
        "Socially sensitive research: Sieber and Stanley's concerns – implications, uses/public policy, validity. Examples: Bowlby's maternal deprivation (used to justify keeping mothers at home), research into sexuality or race.",
        "Benefits: research on eyewitness testimony reformed police interviews; gives a voice to under-represented groups.",
    ]),
    N("rel-attraction", [
        "Buss (1989): over 10,000 people in 37 cultures; men valued youth and attractiveness, women valued resources – supports sexual selection; but self-report and culture may shape preferences.",
        "Clark and Hatfield (1989): 75% of men but no women agreed to sex with a stranger – supports anisogamy; but social norms and safety concerns may explain female responses.",
        "Self-disclosure: Altman and Taylor's social penetration theory; Sprecher and Hendrick (2004) found satisfaction linked to disclosure; cultural differences (Tang et al 2013).",
        "Physical attractiveness: halo effect (Dion et al 1972); Walster et al (1966) computer dance study found people chose the most attractive, contradicting matching.",
        "Filter theory: social demography, similarity in attitudes, complementarity of needs (Kerckhoff and Davis 1962); online dating may reduce social demography filters.",
    ]),
    N("rel-theories", [
        "SET: profit and loss, comparison level (CL) and comparison level for alternatives (CLalt), stages (sampling, bargaining, commitment, institutionalisation). Limitation: hard to define costs and rewards; ignores equity.",
        "Equity theory: dissatisfaction with under-benefit or over-benefit; Utne et al (1984) found equity linked to satisfaction; cultural differences (Aumer-Ryan et al 2007).",
        "Investment model: Le and Agnew (2003) meta-analysis found satisfaction, alternatives and investment predicted commitment; explains abusive relationships (Rusbult and Martz 1995).",
        "Duck's phase model: intra-psychic, dyadic, social, grave-dressing (later resurrection). Strength: real-world application to counselling; limitation: descriptive and based on retrospective data.",
    ]),
    N("rel-virtual", [
        "Self-disclosure in virtual relationships: reduced cues theory (Sproull and Kiesler) – fewer cues cause de-individuation and less disclosure; hyperpersonal model (Walther) – selective self-presentation leads to faster, more intense disclosure.",
        "Absence of gating: online, gates such as appearance and shyness are removed – McKenna and Bargh (1999) found shy people formed relationships more easily online.",
        "Parasocial relationships: one-sided relationships with celebrities. Celebrity Attitude Scale (McCutcheon et al 2002). Absorption-addiction model: absorption then addiction to the celebrity. Attachment explanation: insecure-resistant adults more likely to form PSRs (but McCutcheon et al 2006 found no link).",
    ]),
    N("gen-biology", [
        "Chromosomes: XX female, XY male; the SRY gene on the Y chromosome triggers testes development. Testosterone masculinises the brain and body; oestrogen controls female sexual development; oxytocin bonding.",
        "Klinefelter's syndrome (XXY): taller, reduced body hair, possible language and social difficulties. Turner's syndrome (XO): short stature, no menstrual cycle, higher verbal ability.",
        "Evaluation: the David Reimer case (raised as a girl after a botched circumcision, later lived as a man) supports biological influence; but research on atypical patterns uses small samples, and environment may explain differences.",
        "Bem's Sex Role Inventory: 60 items; high reliability; but cultural and time bound and relies on self-report.",
    ]),
    N("gen-cognitive", [
        "Kohlberg: gender identity (about 2–3 years), gender stability (about 4 years), gender constancy (about 6 years); children then seek same-sex models.",
        "Slaby and Frey (1975): children with high constancy watched same-sex models more – supports Kohlberg.",
        "Martin and Halverson: gender schemas develop once identity is established (about 2–3 years), so children seek gender-appropriate information early; in-group and out-group schemas.",
        "Martin and Little (1990): children under four showed strong gender stereotypes without stability or constancy – supports schema theory over Kohlberg.",
    ]),
    N("gen-social", [
        "Psychodynamic: identification with the same-sex parent at the end of the phallic stage resolves the Oedipus/Electra complex. Limitation: children in single-parent or same-sex-parent families develop typical gender identity (Green 1978).",
        "SLT: differential reinforcement, vicarious reinforcement, modelling; Smith and Lloyd (1978) – babies were given gender-stereotyped toys depending on the clothes they wore.",
        "Culture: Mead's study of tribes in Papua New Guinea (Arapesh, Mundugumor, Tchambuli) – gender roles differed; but Mead was criticised for bias.",
        "Media: Furnham and Farragher (2000) – men shown as autonomous, women as dependent; correlational.",
    ]),
    N("cd-piaget", [
        "Stages: sensorimotor (0–2, object permanence), pre-operational (2–7, egocentrism, failure to conserve), concrete operational (7–11, conservation, but cannot think abstractly), formal operational (11+, abstract reasoning).",
        "Studies: three mountains task (egocentrism); conservation tasks (number, volume); class inclusion.",
        "Evaluation: McGarrigle and Donaldson (1974) – naughty teddy accidentally changed the layout and more children conserved, suggesting Piaget's method underestimated ability; Hughes (1975) policeman doll – 90% of children aged 3½–5 succeeded.",
        "Application to education: discovery learning and readiness.",
    ]),
    N("cd-vygotsky", [
        "Vygotsky: elementary mental functions are innate; higher mental functions develop through culture and language; ZPD; scaffolding; semiotics.",
        "Wood, Bruner and Ross (1976): types of scaffolding – recruitment, reduction of degrees of freedom, direction maintenance, marking critical features, frustration control, demonstration.",
        "Baillargeon: infants show surprise (longer looking) at impossible events – Baillargeon and DeVos (1991) carrot study suggests object permanence much earlier than Piaget claimed.",
        "Limitation: looking time could mean interest or novelty rather than understanding.",
    ]),
    N("cd-social-cognition", [
        "Selman's levels of perspective-taking: undifferentiated (3–6), social-informational (6–8), self-reflective (8–10), third-party (10–12), societal (12+).",
        "Theory of mind: Wimmer and Perner (1983) – false-belief tasks; Baron-Cohen et al (1985) Sally-Anne test – about 80% of autistic children failed, while about 85% of typically developing children passed.",
        "Mirror neurons: Rizzolatti et al found neurons in macaques that fire when performing and observing actions; may underlie empathy; but human evidence is indirect.",
    ]),
    N("scz-classification", [
        "DSM-5 requires at least two symptoms, one of which must be positive; under ICD two or more negative symptoms can be enough.",
        "Reliability: Cheniaux et al (2009) found psychiatrists disagreed on diagnosis (inter-rater reliability low).",
        "Validity: Cheniaux et al found schizophrenia diagnosed more under ICD than DSM – suggesting over- or under-diagnosis.",
        "Gender bias: men diagnosed more; possibly because women have better interpersonal functioning (Cotton et al 2009). Culture bias: African-Caribbean people in the UK much more likely to be diagnosed – hearing voices may be culturally normal.",
        "Symptom overlap with bipolar disorder; co-morbidity with depression and substance abuse.",
    ]),
    N("scz-explanations", [
        "Genetics: Gottesman (1991) – risk of about 48% with MZ twin, 17% DZ twin, 1% general population; candidate genes (polygenic).",
        "Dopamine hypothesis: hyperdopaminergia in subcortical areas (positive symptoms); hypodopaminergia in the prefrontal cortex (negative symptoms).",
        "Neural correlates: enlarged ventricles; reduced activity in the ventral striatum (Juckel et al 2006).",
        "Family dysfunction: schizophrenogenic mother, double-bind theory (Bateson), expressed emotion (high EE linked to relapse).",
        "Cognitive: dysfunctional thought processing – metarepresentation and central control dysfunction (Frith).",
        "Diathesis-stress: Tienari et al (2004) Finnish adoption study – children of schizophrenic mothers raised in dysfunctional families were more likely to develop schizophrenia.",
    ]),
    N("scz-treatments", [
        "Typical antipsychotics (chlorpromazine) block dopamine receptors; atypical antipsychotics (clozapine, risperidone) act on dopamine and serotonin with fewer side effects.",
        "Evaluation: Thornley et al (2003) found chlorpromazine reduced symptoms; side effects include tardive dyskinesia; ethical issues of use as a 'chemical straitjacket'.",
        "CBT: identifying and challenging delusions, normalisation; Jauhar et al (2014) found small benefits.",
        "Family therapy: reduces expressed emotion; Pharoah et al (2010) found reduced relapse.",
        "Token economies: reinforce appropriate behaviour in institutions; ethical concerns; limited generalisation outside hospital.",
        "Interactionist approach: combining drugs with CBT and family therapy (Tarrier et al 2004).",
    ]),
    N("eat-control", [
        "Evolutionary: preference for sweet (energy) and salty (minerals); bitter avoided (toxins); neophobia.",
        "Learning: social learning (parents and peers), cultural influences, media; Birch et al found repeated exposure reduced neophobia.",
        "Neural mechanisms: lateral hypothalamus (hunger centre), ventromedial hypothalamus (satiety centre).",
        "Hormones: ghrelin (stomach, signals hunger), leptin (fat cells, signals fullness).",
    ]),
    N("eat-anorexia", [
        "Genetic: Holland et al (1984) found much higher concordance in MZ than DZ twins, suggesting a genetic component.",
        "Neural: serotonin and dopamine dysfunction.",
        "Family systems theory (Minuchin): enmeshment, autonomy and control.",
        "SLT: modelling, reinforcement, media; Becker et al (2002) Fiji study – eating disorders rose after TV introduced.",
        "Cognitive: distortions and irrational beliefs about body image; perfectionism.",
    ]),
    N("eat-obesity", [
        "Genetic factors: Stunkard et al (1986) adoptee weight resembled biological parents.",
        "Neural: leptin resistance; serotonin; hypothalamus.",
        "Psychological: restraint theory (Herman and Mack 1975), disinhibition, boundary model (Herman and Polivy 1984).",
        "Dieting: success linked to realistic goals and avoiding denial; failure linked to restraint, the 'what the hell' effect and ironic processes of mental control (Wegner).",
    ]),
    N("str-physiology", [
        "Acute stress: SAM pathway – hypothalamus → sympathetic nervous system → adrenal medulla → adrenaline.",
        "Chronic stress: HPA axis – hypothalamus releases CRH → pituitary releases ACTH → adrenal cortex releases cortisol.",
        "Stress and illness: Kiecolt-Glaser et al (1984) medical students had lower immune function during exams; Williams et al (2000) anger and heart disease.",
    ]),
    N("str-sources", [
        "SRRS: 43 life events with LCUs; Rahe et al (1970) correlation between LCUs and illness in Navy personnel.",
        "Daily hassles: DeLongis et al (1982) hassles predicted health better than life events.",
        "Workplace: Marmot et al (1997) civil servants with low control had higher risk of heart disease.",
        "Measures: self-report scales; physiological measures (skin conductance response).",
    ]),
    N("str-managing", [
        "Type A behaviour (Friedman and Rosenman 1959): competitiveness, time urgency, hostility linked to heart disease.",
        "Hardiness (Kobasa 1979): commitment, challenge, control.",
        "Drug therapy: benzodiazepines (increase GABA), beta-blockers (block adrenaline). Quick but side effects and dependency.",
        "SIT (Meichenbaum): conceptualisation, skill acquisition, application. Biofeedback: learning to control physiological responses.",
        "Gender: Taylor et al (2000) tend-and-befriend; social support types – instrumental, emotional, esteem.",
    ]),
    N("agg-biological", [
        "Limbic system: amygdala; Gospic et al (2011) amygdala activity linked to aggression in the ultimatum game.",
        "Serotonin: low levels linked to impulsive aggression (Virkkunen et al 1994).",
        "Testosterone: Giammanco et al (2005) higher testosterone linked to aggression.",
        "Genetics: MAOA-L variant (warrior gene); Brunner et al (1993) Dutch family.",
        "Ethology: Lorenz – ritual displays, innate releasing mechanisms; Tinbergen's stickleback study.",
        "Evolutionary: sexual jealousy and mate retention (Buss); bullying as evolutionary advantage.",
    ]),
    N("agg-social", [
        "Frustration-aggression hypothesis (Dollard et al 1939); Berkowitz's revised version with aggressive cues (Berkowitz and LePage 1967 weapons effect).",
        "SLT: Bandura's Bobo doll; observation and imitation.",
        "De-individuation: Zimbardo; Mann (1981) suicide baiting crowds.",
    ]),
    N("agg-institutional", [
        "Dispositional: importation model (Irwin and Cressey 1962). Situational: deprivation model (Sykes 1958).",
        "Media influences: computer games, desensitisation, disinhibition, cognitive priming; Anderson et al (2010) meta-analysis found link between violent games and aggression.",
    ]),
    N("for-profiling", [
        "Top-down: FBI typology of organised and disorganised offenders. Bottom-up: Canter's investigative psychology; geographical profiling (circle theory).",
        "Evaluation: Copson (1995) found police thought the advice useful in 83% of cases, but it led to the offender in only 3%; Canter's model is more scientific.",
        "Measuring crime: official statistics (underreporting), victim surveys (Crime Survey for England and Wales), offender surveys.",
    ]),
    N("for-explanations", [
        "Atavistic form (Lombroso): physical features (sloping brow, high cheekbones); Goring (1913) found no significant differences.",
        "Genetics: Raine (1993) twin studies; neural explanations (prefrontal cortex).",
        "Eysenck: extraversion, neuroticism, psychoticism; Dunlop et al supported link.",
        "Cognitive: moral reasoning (Kohlberg), cognitive distortions (hostile attribution bias, minimalisation).",
        "Differential association (Sutherland): crime is learned through interaction.",
        "Psychodynamic: inadequate superego (Blackburn 1993).",
    ]),
    N("for-dealing", [
        "Custodial sentencing: deterrence, incapacitation, retribution, rehabilitation; psychological effects (stress, depression, suicide).",
        "Recidivism: Ministry of Justice data show high reoffending rates.",
        "Behaviour modification (token economies); anger management (Novaco); restorative justice (offender meets victim).",
    ]),
    N("add-describing", [
        "Risk factors: genetic vulnerability (Vink et al 2005 twin study on nicotine), stress, personality (neuroticism), family influences, peers.",
    ]),
    N("add-explanations", [
        "Nicotine: brain neurochemistry (dopamine), learning theory (cue reactivity – Carter and Tiffany 1999).",
        "Gambling: learning theory (variable reinforcement – Skinner), cognitive theory (irrational beliefs – Griffiths 1994).",
    ]),
    N("add-reducing", [
        "Drug therapy (varenicline for nicotine), behavioural interventions (aversion therapy, covert sensitisation), CBT.",
        "Theory of planned behaviour (Ajzen): attitudes, subjective norms, perceived behavioural control.",
        "Prochaska's six-stage model: precontemplation, contemplation, preparation, action, maintenance, termination.",
    ]),
]
