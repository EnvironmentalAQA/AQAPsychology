"""More depth for Paper 2 topics, especially research methods (merged by build.py)."""
from gen.model import Note

D = "In more depth"
M = "Exam technique"

NOTES = [
    Note("humanistic", [
        (D, [
            "Free will: humans are active agents who determine their own development; rejects scientific approaches that look for general laws (nomothetic) in favour of the idiographic.",
            "Self-actualisation: the desire to grow psychologically and fulfil potential; only possible when lower needs are met; peak experiences.",
            "Rogers: worth and self-esteem come from <b>unconditional positive regard</b>; incongruence causes anxiety. Client-centred therapy: therapist offers genuineness, empathy and UPR so the client can solve their own problems.",
            "Comparison table: behaviourism – environmental determinism, nomothetic, reductionist; SLT – reciprocal determinism; cognitive – soft determinism, machine reductionism; biological – biological determinism, nature; psychodynamic – psychic determinism, interactionist; humanistic – free will, holist, idiographic.",
        ]),
    ]),
    Note("localisation", [
        (D, [
            "Functional recovery mechanisms: <b>axonal sprouting</b> (new nerve endings connect with undamaged cells), <b>denervation supersensitivity</b> (axons become more aroused to compensate), <b>recruitment of homologous areas</b> on the opposite side.",
            "Factors affecting recovery: age (younger is better), education (cognitive reserve – Schneider et al. 2014: more years of education = more likely to have disability-free recovery), gender (mixed evidence).",
            "Split-brain research: images to the right visual field (left hemisphere) could be named; images to the left visual field could not be named but could be selected with the left hand – shows language lateralised to the left.",
            "Lashley (1950): removed areas of rats' cortex; learning a maze was not lost from any one area – equipotentiality for higher cognitive functions.",
        ]),
        (M, [
            "Common 16-mark question: 'Discuss localisation of function' – describe areas (AO1), then evaluate with brain scans (Petersen et al. 1988), case studies (Tan), and counter-evidence (Lashley; plasticity) and a conclusion.",
        ]),
    ]),
    Note("studying-brain", [
        (D, [
            "fMRI: detects changes in blood oxygenation (haemodynamic response) in active areas; non-invasive, no radiation; spatial resolution about 1–2 mm; temporal resolution about 1–4 s; expensive; shows correlation not causation.",
            "EEG: electrodes on the scalp record electrical activity; patterns (alpha, beta, theta, delta waves); useful for diagnosing epilepsy and studying sleep; temporal resolution about 1 ms; poor spatial resolution.",
            "ERPs: averaged EEG responses to a stimulus (statistical averaging removes background activity); sensory ERPs (within 100 ms) and cognitive ERPs (after 100 ms, e.g. P300).",
            "Post-mortem: brain examined after death to link structure to behaviour (Broca's Tan); allows deep areas to be examined; but causation unclear and retrospective, consent issues.",
        ]),
    ]),
    Note("rhythms", [
        (D, [
            "Siffre (1962, 1972): spent months underground without natural light; his free-running sleep–wake cycle settled at just over 24 hours (about 25), showing an endogenous rhythm that is normally reset by light.",
            "Aschoff and Wever (1976): bunker participants also had cycles of 24–25 hours; Folkard et al. (1985) could not shift participants to a 22-hour cycle.",
            "Menstrual cycle: around 28 days; regulated by oestrogen, progesterone, LH; McClintock (1998) synchronisation via pheromones in sweat (68% of women experienced change).",
            "Seasonal affective disorder: infradian (circannual) rhythm linked to melatonin.",
            "Ultradian: stages of sleep cycle ~90 minutes; stages 1–2 light sleep (alpha and theta waves), 3–4 slow-wave sleep (delta), REM (dreaming).",
            "SCN in the hypothalamus receives light from the optic chiasm and passes information to the pineal gland, which increases melatonin at night to induce sleep. Ralph et al. (1990): SCN transplants in hamsters transferred rhythms.",
            "Exogenous zeitgebers: light (Campbell and Murphy 1998 – light on the back of the knees shifted rhythms), social cues (meal times). Jet lag and shift work show desynchronisation.",
        ]),
    ]),
    Note("rm-methods", [
        (D, [
            "<b>Lab experiment</b>: IV manipulated in a controlled environment; high control, replicable, causation; but low mundane realism and demand characteristics.",
            "<b>Field experiment</b>: IV manipulated in a natural setting; higher realism; less control; ethical issues (no consent).",
            "<b>Natural experiment</b>: IV varies naturally (not manipulated by the researcher), e.g. Romanian orphans; DV may be in a lab; real-world issues; no random allocation.",
            "<b>Quasi-experiment</b>: IV is a difference between people (age, gender, diagnosis); cannot randomly allocate, so confounding variables possible.",
            "<b>Observations</b>: naturalistic vs controlled; covert vs overt; participant vs non-participant; behavioural categories, event sampling, time sampling; inter-observer reliability.",
            "<b>Self-report</b>: questionnaires (open and closed questions; quick, large samples; social desirability bias) and interviews (structured, unstructured, semi-structured; interviewer effects).",
            "<b>Correlation</b>: relationship between two co-variables; positive, negative, zero; no causation; useful starting point.",
            "<b>Case study</b>: in-depth study of one person or a small group; rich qualitative data; not generalisable; researcher bias.",
            "<b>Content analysis</b>: systematic analysis of media; coding into categories; thematic analysis for qualitative themes.",
        ]),
        (M, [
            "'Identify the method' answers must use the stem: 'a natural experiment because the IV (the introduction of TV) was not controlled by the researcher'.",
            "'Explain one limitation' = identify the limitation + explain why it matters in this study (+ consequence).",
        ]),
    ]),
    Note("rm-design", [
        (D, [
            "Hypotheses: directional (one-tailed) when previous research predicts a direction; non-directional (two-tailed) when it does not. Null hypothesis: no difference/relationship.",
            "Extraneous variables: participant variables (controlled by matched pairs or random allocation), situational variables (controlled by standardisation). Confounding variables vary systematically with the IV.",
            "Demand characteristics (participants guess the aim) – reduced by single-blind procedures; investigator effects – reduced by double-blind procedures.",
            "Experimental designs: <b>independent groups</b> (no order effects; participant variables – use random allocation), <b>repeated measures</b> (controls participant variables; order effects – counterbalance with ABBA), <b>matched pairs</b> (matched on key variable; time-consuming).",
            "Sampling: random (every member has an equal chance; e.g. names in a hat), systematic (every nth), stratified (proportional subgroups – most representative), opportunity (convenient; biased), volunteer (self-selected; may be keener).",
            "Ethical issues and solutions: informed consent (presumptive, prior general, retrospective), deception (debriefing), protection from harm, right to withdraw, privacy and confidentiality; BPS code of ethics; ethics committees use cost–benefit analysis.",
            "Pilot studies: small-scale trial to check procedures, materials and timings.",
        ]),
        (M, [
            "Write a fully operationalised hypothesis: 'Participants who revise with music will recall fewer words out of 20 than those who revise in silence'.",
            "Explain how to do random allocation: 'put names in a hat; the first 10 drawn go to condition A'.",
        ]),
    ]),
    Note("rm-data", [
        (D, [
            "Mean (uses all data; distorted by extreme values), median (not affected by outliers; less sensitive), mode (useful for nominal data; may be more than one).",
            "Range (easy, affected by extremes), standard deviation (precise spread around the mean).",
            "Graphs: bar chart (discrete categories), histogram (continuous data), scattergram (correlations), line graph, tables (summarise raw data).",
            "Normal distribution: mean, median, mode in the centre; skewed distributions – positive skew (tail to the right, mean > median > mode), negative skew (tail to the left, mean < median < mode).",
            "Levels of measurement: nominal (categories), ordinal (ranked, subjective scales), interval (equal units, standardised).",
            "Percentages, ratios, fractions, standard form, significant figures, estimation.",
        ]),
    ]),
    Note("rm-inferential", [
        (D, [
            "Sign test: for a difference, related design (repeated measures or matched pairs), nominal data; count + and – signs, ignore zeros; S = less frequent sign; significant if S ≤ critical value.",
            "Choosing tests: <b>difference</b> – unrelated + nominal = chi-squared; unrelated + ordinal = Mann-Whitney; unrelated + interval = unrelated t-test; related + nominal = sign test; related + ordinal = Wilcoxon; related + interval = related t-test. <b>Correlation</b> – ordinal = Spearman's rho; interval = Pearson's r; nominal association = chi-squared.",
            "p ≤ 0.05 means there is no more than a 5% probability that the result is due to chance. A stricter level (0.01) is used when results matter more (drug trials) or replicating research.",
            "<b>Type I error</b>: rejecting a true null (false positive) – more likely with a lenient level (0.10). <b>Type II error</b>: accepting a false null (false negative) – more likely with a strict level (0.01).",
        ]),
        (M, [
            "Justify a test: 'the Wilcoxon test is appropriate because the study looks for a <b>difference</b>, uses a <b>repeated measures</b> design, and the data are <b>ordinal</b> (ratings)'.",
            "Compare calculated and critical values correctly: for most tests the calculated value must be ≥ critical; for Mann-Whitney, Wilcoxon and sign test it must be ≤ critical (the R rule: if R is in the test name, calculated ≥ critical).",
        ]),
    ]),
    Note("rm-science", [
        (D, [
            "Paradigm (Kuhn): shared assumptions within a science; psychology lacks a universal paradigm (pre-science); paradigm shifts occur when evidence accumulates against the old paradigm.",
            "Theory construction and hypothesis testing: inductive vs deductive.",
            "Peer review: experts assess research before publication to check validity and prevent fraud; problems – anonymity may be used to criticise rivals, publication bias (file drawer problem), slow.",
            "Reliability: consistency; test-retest, inter-observer (correlation of +0.8 or more). Improve by standardised procedures and operationalised behavioural categories.",
            "Validity: internal (measures what it intends), external (generalisability: ecological, temporal, population); face and concurrent validity; improve with controls, blind procedures, triangulation.",
            "Implications for the economy: research into mental illness (absence from work costs the UK economy billions); attachment research on the role of fathers supports flexible working.",
        ]),
        (M, [
            "If asked how to assess reliability, describe test-retest or inter-observer with the correlation threshold; if asked how to improve it, give a change to the procedure – don't mix these up.",
        ]),
    ]),
]
