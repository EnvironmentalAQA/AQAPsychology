"""More depth for the Paper 3 options and the thinner Paper 1 topics (merged by build.py)."""
from gen.model import Note

D = "In more depth"
A = "More evaluation (AO3)"

NOTES = [
    Note("resistance", [
        (D, [
            "Social support in obedience: in Milgram's variation with two disobedient confederate teachers, obedience to 450 V fell from 65% to 10% – the dissenters model disobedience and share responsibility.",
            "Social support in conformity: Allen and Levine (1971) – conformity fell even when the dissenter wore thick glasses and could clearly not see well, showing it is the breaking of unanimity that matters.",
            "Locus of control is a continuum; high internals are more self-confident, more achievement-oriented, less need for social approval – so less likely to conform or obey.",
        ]),
        (A, [
            "LOC may only matter in new situations; in familiar situations past behaviour is a better predictor (Rotter 1982).",
            "Real-world application: understanding resistance can inform training (e.g. whistleblowing).",
        ]),
    ]),
    Note("minority-influence", [
        (D, [
            "Moscovici et al. (1969): 6 participants (4 real, 2 confederates) judged 36 blue slides; consistent confederates calling them green produced 8.42% green answers; 32% of participants gave the same answer at least once.",
            "Wood et al. (1994) meta-analysis of 97 studies: minorities seen as consistent were most influential.",
            "Nemeth (1986): flexible minorities who compromised were more persuasive than rigid ones.",
            "Steps in social change through minority influence: drawing attention (e.g. 1960s civil rights marches) → consistency (repeated protests) → deeper processing (people think about the injustice) → augmentation principle (risks taken increase impact) → snowball effect (Civil Rights Act 1964) → social cryptomnesia.",
            "Social norms interventions use majority influence: telling young adults that most of them do not drink and drive (Perkins et al. 2010, Montana – drink-driving fell by 13.7%).",
        ]),
        (A, [
            "Minority influence research uses artificial tasks with no real consequences, so it may not reflect how minorities influence real issues.",
            "Martin et al. (2003): minority messages led to deeper processing and more resistance to counter-persuasion – support for internalisation.",
            "The barriers to social change: people may resist identifying with 'deviant' minorities (Bashir et al. 2013 – people avoided behaving like stereotypical activists).",
        ]),
    ]),
    Note("eat-anorexia", [
        (D, [
            "Genetic: Holland et al. (1988) – 56% concordance for MZ twins vs 5% for DZ; polygenic.",
            "Neural: serotonin dysfunction (Bailer et al. 2007 – higher serotonin activity in recovered patients linked to anxiety); dopamine overactivity in the caudate nucleus (Kaye et al. 2005).",
            "Family systems theory (Minuchin): enmeshment, rigidity, overprotection, conflict avoidance; anorexia as a struggle for autonomy and control.",
            "Social learning: modelling thin role models, media reinforcement (Becker et al. 2002 – Fijian girls developed eating concerns after TV arrived), peer influence.",
            "Cognitive: distortions (overestimating body size), irrational beliefs (perfectionism – Lilenfeld et al. 1998).",
        ]),
        (A, [
            "Family systems theory: supported by family therapy outcomes, but family patterns may be a result of anorexia; blames families.",
            "Social learning: explains rising rates and cultural differences, but not why only some exposed people develop anorexia.",
            "Cognitive: supports CBT, but distortions may be a consequence of anorexia.",
        ]),
    ]),
    Note("eat-obesity", [
        (D, [
            "Genetic: Stunkard et al. (1986) adoption study – BMI of adoptees correlated with biological parents; FTO gene.",
            "Neural: low serotonin and dopamine reward deficiency (Wang et al. 2001 – fewer D2 receptors in obese people).",
            "<b>Restraint theory</b> (Herman and Mack 1975): restrained eaters who diet become more likely to overeat – the 'what the hell' effect.",
            "<b>Disinhibition</b>: loss of control in response to emotional cues (stress) or external cues (food availability).",
            "<b>Boundary model</b> (Herman and Polivy 1984): restrained eaters set a cognitive diet boundary; once crossed they overeat to the satiety boundary.",
            "Why dieting fails: denial makes food more desirable (Wegner's ironic processes), restriction leads to binges, biological set points. Success: avoiding denial, setting realistic goals, social support (Redden 2008: detail focus).",
        ]),
        (A, [
            "Psychological explanations have support (Wardle and Beales 1988: obese women on a restrained diet ate more than those exercising or untreated), but the interaction with biological factors is complex.",
            "Most evidence is from lab studies with milkshakes and ice cream, lacking ecological validity.",
        ]),
    ]),
    Note("str-physiology", [
        (D, [
            "Selye (1936) exposed rats to stressors and saw a common pattern of responses.",
            "Effects of cortisol: releases stored glucose, reduces sensitivity to pain, but suppresses the immune system.",
            "Cardiovascular disorders: Williams (2000) – high anger scorers were 2.5 times more likely to have a heart attack; Orth-Gomér et al. (2000) – marital stress in women linked to coronary heart disease.",
            "Immunosuppression: Kiecolt-Glaser et al. (1995) – wounds took 9 days longer to heal in carers of Alzheimer's patients.",
            "Segerstrom and Miller (2004) meta-analysis: short-term stress can boost immunity (immunoenhancement); chronic stress suppresses it.",
        ]),
        (A, [
            "GAS was based on rats, so may not generalise; it ignores psychological appraisal (Lazarus).",
            "Correlational evidence – lifestyle factors (smoking, drinking) may explain the link between stress and illness.",
        ]),
    ]),
    Note("str-sources", [
        (D, [
            "SRRS (Holmes and Rahe 1967): 43 life events with life change units (death of a spouse 100, marriage 50); Rahe et al. (1970) – navy personnel with higher scores had more illness (r = +0.118).",
            "Daily hassles: DeLongis et al. (1982) – hassles correlated more strongly with health than life events; uplifts may offset hassles. Amplification and accumulation explanations.",
            "Workplace: Marmot et al. (1997) – Whitehall civil servants in low-control jobs were more likely to develop cardiovascular disease; Johansson et al. (1978) – sawmill finishers with repetitive, high-responsibility jobs had more illness.",
            "Physiological measures: skin conductance response (sweat gland activity via the sympathetic nervous system); cortisol in saliva or hair.",
        ]),
        (A, [
            "Self-report scales are subjective: life events have different meanings for different people (marriage may not be stressful).",
            "Physiological measures are objective but responses vary between people (stabiles and labiles).",
        ]),
    ]),
    Note("str-managing", [
        (D, [
            "Type A: competitive, time-pressured, hostile. Friedman and Rosenman's Western Collaborative Group Study: Type A men were twice as likely to develop CHD after 8.5 years; Ragland and Brand (1988) follow-up found no link with mortality. Hostility may be the key factor.",
            "Hardiness (Kobasa 1979): executives high in control, commitment and challenge were less ill under stress; Maddi et al. (1987) Illinois Bell Telephone.",
            "Drug therapy: benzodiazepines enhance GABA (inhibitory) – reduce anxiety; beta-blockers block adrenaline at beta-adrenergic receptors in the heart – reduce physical symptoms. Quick but treat symptoms, side effects, dependency.",
            "Stress inoculation therapy (Meichenbaum 1985): conceptualisation, skill acquisition and rehearsal, application and follow-through.",
            "Biofeedback: monitoring physiological responses, relaxation, operant reinforcement, transfer.",
            "Social support: instrumental, emotional, esteem. Taylor et al. (2000) 'tend and befriend' in women; Cohen et al. (2015) – hugs protected against infection.",
        ]),
    ]),
    Note("agg-biological", [
        (D, [
            "Amygdala reactivity predicts aggression (Gospic et al. 2011); orbitofrontal cortex regulates the amygdala – low serotonin reduces self-control (Virkkunen et al. 1994).",
            "Testosterone: Giammanco et al. (2005) – castration reduced aggression in animals; Dolan et al. (2001) – positive correlation in offenders. Dual-hormone hypothesis: high testosterone leads to aggression only when cortisol is low (Carré and Mehta 2011).",
            "MAOA-L gene (warrior gene): Brunner et al. (1993) – Dutch family males with a MAOA mutation; Caspi et al. (2002) – MAOA-L plus childhood maltreatment predicted antisocial behaviour (diathesis–stress).",
            "Twin studies: Coccaro et al. (1997) – 50% heritability of direct aggression.",
            "Ethology: Lorenz – ritual signalling; Tinbergen (1951) – stickleback fish attacked red-bellied models (sign stimulus triggers an FAP).",
            "Evolutionary: Buss (1993) – sexual jealousy leads to mate retention strategies; Wilson et al. (1995) – direct guarding linked to partner violence. Bullying as an adaptive strategy (Volk et al. 2012).",
        ]),
    ]),
    Note("agg-social", [
        (D, [
            "Frustration-aggression (Dollard et al. 1939): frustration always leads to aggression; catharsis; displacement onto easier targets. Berkowitz's revision – aggressive cues (weapon effect, Berkowitz and LePage 1967).",
            "Social learning: Bandura et al. (1961) Bobo doll; vicarious reinforcement (Bandura and Walters 1963); self-efficacy in aggression.",
            "Deindividuation (Zimbardo 1969): anonymity reduces self-awareness and personal responsibility; women in lab coats and hoods gave twice as many shocks. Mann (1981): baiting crowds in suicide incidents more likely in darkness and large crowds.",
        ]),
        (A, [
            "Frustration-aggression: catharsis is not supported (Bushman 2002 – venting increased anger).",
            "SLT explains cultural differences (!Kung San) but underplays biology.",
            "Deindividuation: Gergen et al. (1973) found anonymity sometimes increases prosocial behaviour; Postmes and Spears (1998) meta-analysis found weak support – social norms explain more.",
        ]),
    ]),
    Note("agg-institutional", [
        (D, [
            "Dispositional: importation model (Irwin and Cressey 1962) – prisoners bring in values and norms. DeLisi et al. (2011) – juvenile inmates with histories of trauma, substance abuse and violence were more violent; but DeLisi et al. (2004) – gang members were no more violent than other inmates.",
            "Situational: deprivation model (Sykes 1958) – loss of liberty, autonomy, goods, heterosexual relations and security cause aggression. Cunningham et al. (2010): many inmate homicides in Texas prisons were linked to deprivations (drugs, relationships, possessions).",
            "Media: Gentile et al. (2004) – exposure to violent video games associated with more fights; Anderson and Bushman (2001) meta-analysis. Cognitive priming, desensitisation (Krahé et al. 2011 – lower physiological arousal), disinhibition.",
        ]),
    ]),
    Note("for-profiling", [
        (D, [
            "Top-down: organised offenders (planned, controlled, high intelligence, skilled job) and disorganised offenders (impulsive, chaotic, low intelligence). Process: data assimilation, crime scene classification, crime reconstruction, profile generation.",
            "Bottom-up: investigative psychology (Canter) – statistical patterns, interpersonal coherence, forensic awareness; geographical profiling – circle theory: marauders and commuters; Canter's work on the 'Railway Rapist' John Duffy.",
            "Measuring crime: official statistics (under-reporting – 'dark figure'), victim surveys (Crime Survey for England and Wales), offender surveys.",
        ]),
        (A, [
            "Top-down: based on interviews with 36 US killers; the typology is oversimplified (Canter et al. 2004 found little evidence of a separate disorganised type).",
            "Bottom-up: more objective, scientific and applicable to many crimes; but Copson (1995) found profiling led to an arrest in only about 3% of cases.",
        ]),
    ]),
    Note("for-explanations", [
        (D, [
            "Atavistic form (Lombroso 1876): criminals as genetic throwbacks with features (heavy brow, strong jaw, sloping forehead). Goring (1913) found no differences – theory discredited but shifted criminology to science.",
            "Genetic: Lange (1929) – 10 of 13 MZ twins both criminal; Christiansen (1977) – 35% MZ concordance vs 13% DZ for males. Diathesis–stress. Neural: Raine et al. (1997) – lower prefrontal activity in murderers; mirror neuron deficits.",
            "Eysenck: criminal personality is extravert, neurotic and psychotic; biological basis (ANS underarousal); socialisation fails.",
            "Cognitive: Kohlberg – offenders at the pre-conventional level (Palmer and Hollin 1998); cognitive distortions – hostile attribution bias, minimalisation.",
            "Differential association theory (Sutherland 1939): crime learned through interactions with others (attitudes and techniques).",
            "Psychodynamic: inadequate superego (weak, deviant, over-harsh) – Blackburn; Bowlby's affectionless psychopathy.",
        ]),
    ]),
    Note("for-dealing", [
        (D, [
            "Custodial sentencing aims: deterrence (individual and general), incapacitation, retribution, rehabilitation. Psychological effects: stress, depression, institutionalisation, prisonisation; suicide risk.",
            "Recidivism: about 25% of all adult offenders in England and Wales reoffend within a year, but the rate is much higher for people released from prison, especially after short sentences.",
            "Behaviour modification: token economy – reinforce desirable behaviour (Hobbs and Holt 1976); easy to implement but may not transfer outside prison.",
            "Anger management: cognitive preparation, skill acquisition, application practice (Novaco); Keen et al. (2000) found improved awareness of anger.",
            "Restorative justice: offender and victim meet; focus on repairing harm; Strang et al. (2013) – reduced reoffending; needs the offender to show remorse and the victim to participate.",
        ]),
    ]),
    Note("add-describing", [
        (D, [
            "Physical dependence: withdrawal symptoms when the substance stops (sweating, nausea for nicotine). Psychological dependence: compulsion to use for pleasure or relief. Tolerance: reduced response requiring a higher dose.",
            "Risk factors: genetic (Vink et al. 2005 – 75% heritability for nicotine dependence, 44% for smoking initiation), stress (self-medication), personality (impulsivity, neuroticism), family influence (parental attitudes – Bahr et al. 2005), peers (social identity theory).",
        ]),
    ]),
    Note("add-explanations", [
        (D, [
            "Nicotine: binds to nicotinic receptors on the ventral tegmental area, causing dopamine release in the nucleus accumbens (reward pathway); desensitisation hypothesis. Learning: cue reactivity – environmental cues (lighter, coffee) become CSs that trigger cravings (Carter and Tiffany 1999).",
            "Gambling: partial and variable reinforcement (unpredictable wins maintain behaviour; 'near misses'); cognitive biases – gambler's fallacy, illusion of control, skill orientation (Griffiths 1994: regular fruit-machine gamblers made more irrational verbalisations).",
        ]),
    ]),
    Note("add-reducing", [
        (D, [
            "Drug therapy: nicotine replacement (patches, gum), varenicline (partial agonist), naltrexone for gambling (opioid antagonist).",
            "Aversion therapy: pairing the addiction with an unpleasant stimulus (emetic drugs; rapid smoking). Covert sensitisation: imagining the unpleasant consequences.",
            "CBT for gambling: functional analysis, cognitive restructuring, skills training (Petry et al. 2006).",
            "Theory of planned behaviour: attitudes, subjective norms and perceived behavioural control → intention → behaviour. Prochaska's model: precontemplation, contemplation, preparation, action, maintenance, termination.",
        ]),
    ]),
]
