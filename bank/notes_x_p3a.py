"""Fuller notes for Paper 3: issues and debates, relationships, gender, cognition and development (merged by build.py)."""
from gen.model import Note

K = "Key content"
E = "Evaluation points (AO3)"
W = "How to word it for the marks"

NOTES = [
    Note("bias", [
        (K, [
            "<b>Gender bias</b>: <b>universality</b> is the aim of finding laws that apply to everyone. <b>Alpha bias</b> exaggerates differences between men and women (Freud's view of women's weaker superego). <b>Beta bias</b> ignores or minimises differences (fight or flight research on male samples; Taylor et al. 2000 proposed 'tend and befriend' for women). <b>Androcentrism</b>: male behaviour as the norm.",
            "<b>Culture bias</b>: <b>ethnocentrism</b> (judging other cultures by one's own standards – Ainsworth's Strange Situation and Japanese infants); <b>cultural relativism</b> (behaviour should be understood in its cultural context); <b>etic</b> (studying from outside and assuming universality) vs <b>emic</b> (from inside a culture). Individualist vs collectivist cultures.",
        ]),
        (E, [
            "Reflexivity: researchers now recognise the effect of their own values (feminist psychology, Worell's criteria).",
            "Gender bias may promote sexism in research (few women in senior positions in psychology), affecting what is studied.",
            "Cross-cultural research has improved understanding, but the individualist/collectivist distinction may be outdated (Takano and Osaka 1999 found little difference between the USA and Japan).",
            "Unlocking the test of bias: examine where samples come from – Western, Educated, Industrialised, Rich, Democratic (WEIRD).",
        ]),
        (W, [
            "Use an example of each bias from topics you know and explain the <b>consequence</b>: 'this beta bias led to fight or flight being presented as universal'.",
        ]),
    ], keys=[("Alpha bias", "Exaggerating differences between groups."), ("Beta bias", "Ignoring or minimising differences."), ("Imposed etic", "Applying a theory from one culture to another as if universal.")],
       mistakes=["Giving vague examples of bias without precise detail.", "Confusing alpha and beta bias."]),

    Note("free-will", [
        (K, [
            "<b>Free will</b>: humans can make choices free from biological or environmental forces (humanistic approach).",
            "<b>Determinism</b>: behaviour is caused by internal or external forces. <b>Hard determinism</b>: all behaviour has a cause (fatalism). <b>Soft determinism</b> (James): behaviour has a cause but we have some choice within limits.",
            "Types: <b>biological</b> (genes, neurochemistry), <b>environmental</b> (conditioning – Skinner), <b>psychic</b> (unconscious – Freud).",
            "<b>Scientific emphasis on causal explanations</b>: the basis of science is that every event has a cause; prediction and control.",
        ]),
        (E, [
            "Free will has face validity and is linked to good mental health (Roberts et al. 1987 – fatalistic adolescents at greater risk of depression).",
            "Determinism is consistent with science, but hard determinism conflicts with the legal system (moral responsibility) and is unfalsifiable.",
            "Libet (1985): brain activity preceded the conscious decision to move, suggesting decisions may be determined before awareness.",
        ]),
        (W, [
            "Match the type of determinism to approaches precisely, then evaluate implications.",
        ]),
    ], keys=[("Soft determinism", "Behaviour is caused but people have some conscious choice."), ("Psychic determinism", "Behaviour caused by unconscious conflicts.")],
       mistakes=["Treating all determinism as the same."]),

    Note("nature-nurture", [
        (K, [
            "<b>Nature</b>: behaviour is inherited (genes); <b>heritability coefficient</b> (0 to 1; IQ about 0.5 – Plomin). <b>Nurture</b>: environment, from prenatal to cultural (Lerner's levels).",
            "<b>Interactionist approach</b>: diathesis–stress model (genetic vulnerability + environmental trigger); <b>epigenetics</b> (environment switches genes on or off, e.g. Dutch Hunger Winter).",
            "Positions of approaches: biological (nature), behaviourist (nurture), cognitive (both – innate processes shaped by experience), humanistic (nurture through conditions of worth).",
        ]),
        (E, [
            "Twin and adoption studies separate influences but share environments, so heritability estimates may be inflated.",
            "Implications: nature explanations risk eugenics; nurture explanations may lead to blaming parents.",
            "The debate may be meaningless because the two interact (constructivism – people create their nurture by their nature – Plomin's niche-picking).",
        ]),
        (W, [
            "Use specific examples (OCD genes, Little Albert) to illustrate each side.",
        ]),
    ], keys=[("Heritability coefficient", "Proportion of variation in a trait due to genes."), ("Epigenetics", "Changes in gene expression caused by environment.")],
       mistakes=["Presenting nature and nurture as wholly separate."]),

    Note("holism", [
        (K, [
            "<b>Holism</b>: studying the whole person or system (humanistic psychology, Gestalt). <b>Reductionism</b>: breaking behaviour into smaller parts.",
            "Levels of explanation: socio-cultural, psychological, physical/behavioural, physiological, neurochemical.",
            "<b>Biological reductionism</b> (OCD to serotonin), <b>environmental reductionism</b> (S–R links), <b>machine reductionism</b> (cognitive).",
        ]),
        (E, [
            "Reductionism allows scientific testing and useful treatments (drugs), but may oversimplify and ignore context (Zimbardo's prison: group behaviour).",
            "Holism explains complex behaviour but is hard to test and gives few practical solutions.",
        ]),
        (W, [
            "Use the levels of explanation and show how one behaviour can be explained at different levels.",
        ]),
    ], keys=[("Levels of explanation", "Different ways of explaining behaviour from the cultural to the molecular.")],
       mistakes=["Muddling reductionism with determinism."]),

    Note("idiographic-ethics", [
        (K, [
            "<b>Idiographic</b>: studying individuals in depth, qualitative (case studies; humanistic, psychodynamic). <b>Nomothetic</b>: general laws from large samples (lab experiments; behaviourist, biological).",
            "<b>Ethical implications</b> and <b>social sensitivity</b> (Sieber and Stanley 1988): implications for participants and for the groups represented; issues of framing the question, use of findings, privacy, validity.",
            "Socially sensitive research: research into race, gender, sexuality, addiction; e.g. Bowlby's research used to keep mothers at home.",
        ]),
        (E, [
            "Idiographic research is rich but not generalisable; nomothetic research loses the individual.",
            "Socially sensitive research can benefit groups (Ainsworth informed childcare), but can also be misused (IQ research and eugenics).",
        ]),
        (W, [
            "Give a concrete example of research and explain who it may affect.",
        ]),
    ], keys=[("Social sensitivity", "Research with potential social consequences for participants or groups.")],
       mistakes=["Discussing ethics in general without linking to implications for society."]),

    Note("rel-attraction", [
        (K, [
            "<b>Sexual selection</b>: <b>anisogamy</b> (differences between sex cells) leads to <b>inter-sexual selection</b> (females choose quality – the 'choosy female') and <b>intra-sexual selection</b> (males compete). Clark and Hatfield (1989): 75% of men vs 0% of women agreed to sex with a stranger.",
            "<b>Self-disclosure</b> (Altman and Taylor's social penetration theory): reciprocal, gradual revealing of breadth and depth.",
            "<b>Physical attractiveness</b>: symmetry, neoteny; <b>halo effect</b>; <b>matching hypothesis</b> (Walster et al.).",
            "<b>Filter theory</b> (Kerckhoff and Davis 1962): social demography → similarity in attitudes → complementarity of needs.",
        ]),
        (E, [
            "Evolutionary explanations have support but underplay social and cultural change (contraception, women's economic independence).",
            "Matching hypothesis: Feingold's meta-analysis supports matching; but online dating shows people aim higher (Taylor et al. 2011).",
            "Filter theory: difficulty establishing what is a filter; direction of causality (similarity may develop).",
        ]),
        (W, [
            "Name the evolutionary concept precisely (inter-sexual vs intra-sexual).",
        ]),
    ], keys=[("Anisogamy", "Difference between male and female sex cells."), ("Matching hypothesis", "People choose partners of similar attractiveness.")],
       mistakes=["Confusing inter- and intra-sexual selection."]),

    Note("rel-theories", [
        (K, [
            "<b>Social exchange theory</b> (Thibaut and Kelley): rewards minus costs; comparison level and comparison level for alternatives; stages: sampling, bargaining, commitment, institutionalisation.",
            "<b>Equity theory</b> (Walster): fairness matters more than profit; under-benefiting and over-benefiting cause dissatisfaction.",
            "<b>Rusbult's investment model</b>: commitment depends on satisfaction, comparison with alternatives and <b>investment size</b> (intrinsic and extrinsic).",
            "<b>Duck's phase model</b> of breakdown: intra-psychic, dyadic, social, grave-dressing (and resurrection).",
        ]),
        (E, [
            "SET: the terms reward and cost are hard to define; direction of cause.",
            "Investment model explains why people stay in abusive relationships (Rusbult and Martz 1995).",
            "Duck's model: describes but does not explain why breakdown occurs; based on retrospective accounts.",
        ]),
        (W, [
            "Apply each phase of Duck's model to scenario quotes.",
        ]),
    ], keys=[("Comparison level for alternatives", "Whether we could get more rewards elsewhere."), ("Grave-dressing", "Creating a story of the relationship's end.")],
       mistakes=["Mixing up social exchange and equity theory."]),

    Note("rel-virtual", [
        (K, [
            "<b>Virtual relationships</b>: self-disclosure may increase (hyperpersonal model – Walther) or decrease (reduced cues theory – Sproull and Kiesler). <b>Gating</b>: obstacles to relationships (appearance, stammer) removed online.",
            "<b>Parasocial relationships</b>: one-sided relationships with celebrities. Levels (Giles and Maltby): entertainment-social, intense-personal, borderline-pathological. Explanations: absorption-addiction model; attachment theory (insecure-resistant more likely).",
        ]),
        (E, [
            "Virtual: research may be outdated as online life has changed.",
            "Parasocial: mostly self-report correlational research.",
        ]),
        (W, [
            "Focus on self-disclosure and gating where the question asks, not a pre-prepared answer on virtual relationships in general.",
        ]),
    ], keys=[("Gating", "Barriers that restrict relationship formation face-to-face."), ("Absorption-addiction model", "Parasocial relationships intensify as a person becomes absorbed.")],
       mistakes=["Writing pre-prepared general answers."]),

    Note("gen-biology", [
        (K, [
            "Sex (biological) vs gender (psychological and social). Sex-role stereotypes. <b>Androgyny</b>: high masculine and feminine traits; Bem Sex Role Inventory (BSRI).",
            "Chromosomes (XX, XY; SRY gene) and hormones: testosterone (male development, aggression), oestrogen, oxytocin.",
            "Atypical sex chromosome patterns: <b>Klinefelter's syndrome</b> (XXY – tall, reduced body hair, poor language skills) and <b>Turner's syndrome</b> (XO – no menstruation, short, high reading ability).",
        ]),
        (E, [
            "Biological explanations are supported by hormone research but ignore social influences; case studies of atypical patterns cannot separate biology from environment.",
        ]),
        (W, [
            "Keep the focus on gender, not on aggression or testosterone alone.",
        ]),
    ], keys=[("Androgyny", "Display of both masculine and feminine traits."), ("Klinefelter's syndrome", "XXY sex chromosome pattern.")],
       mistakes=["Discussing testosterone and aggression without reference to gender."]),

    Note("gen-cognitive", [
        (K, [
            "<b>Kohlberg's theory</b>: gender identity (about 2), gender stability (about 4), gender constancy (about 6); children seek same-gender models once constancy is achieved.",
            "<b>Gender schema theory</b> (Martin and Halverson): children seek information once identity is reached (about 2–3); in-group and out-group schemas.",
        ]),
        (E, [
            "Kohlberg: Slaby and Frey (1975) support; but children show gender behaviour before constancy.",
            "Gender schema: explains rigidity of stereotypes; less able to explain why schemas develop.",
        ]),
        (W, [
            "Apply stages to child examples with ages.",
        ]),
    ], keys=[("Gender constancy", "Understanding that gender is fixed across situations."), ("Gender schema", "Mental framework about gender.")],
       mistakes=["Confusing gender stability and constancy."]),

    Note("gen-social", [
        (K, [
            "<b>Psychodynamic</b>: Oedipus and Electra complexes, identification with the same-sex parent.",
            "<b>Social learning</b>: observation, imitation, reinforcement, vicarious reinforcement, mediational processes.",
            "<b>Culture and media</b>: Mead's study (Arapesh, Mundugumor, Tchambuli); media stereotypes.",
            "<b>Atypical gender development</b>: gender dysphoria; biological and social explanations.",
        ]),
        (E, [
            "Psychodynamic: untestable; Little Hans is a case study.",
            "SLT: supported by research on parental reinforcement (Smith and Lloyd 1978); does not explain why children are selective.",
        ]),
        (W, [
            "Use named studies with findings.",
        ]),
    ], keys=[("Identification", "Adopting attitudes and behaviour of a role model.")],
       mistakes=["Describing SLT without application to gender."]),

    Note("cd-piaget", [
        (K, [
            "<b>Schemas</b>, <b>assimilation</b> (fitting new information into existing schemas), <b>accommodation</b> (changing schemas), <b>equilibration</b>.",
            "Stages: sensorimotor (0–2, object permanence), pre-operational (2–7, egocentrism, lack of conservation, class inclusion), concrete operational (7–11, conservation), formal operational (11+, abstract reasoning).",
        ]),
        (E, [
            "Piaget underestimated children (McGarrigle and Donaldson 'naughty teddy'; Hughes's policeman doll).",
            "Strong influence on education (discovery learning).",
        ]),
        (W, [
            "Apply each concept to a scenario with ages.",
        ]),
    ], keys=[("Object permanence", "Understanding that objects exist when out of sight."), ("Conservation", "Quantity stays the same despite changes in appearance.")],
       mistakes=["Confusing assimilation and accommodation."]),

    Note("cd-vygotsky", [
        (K, [
            "<b>Vygotsky</b>: zone of proximal development, more knowledgeable others, scaffolding (Wood, Bruner and Ross 1976), the role of culture and language.",
            "<b>Baillargeon</b>: violation of expectation research – infants have more knowledge of the physical world than Piaget suggested (object permanence earlier).",
        ]),
        (E, [
            "Vygotsky: supported by Wood et al.; underplays biological factors.",
            "Baillargeon: looking time may not show understanding.",
        ]),
        (W, [
            "When comparing with Piaget, use Piaget for comparison rather than describing it.",
        ]),
    ], keys=[("Scaffolding", "Support adjusted to the learner's level.")],
       mistakes=["Simply describing Piaget when asked to compare."]),

    Note("cd-social-cognition", [
        (K, [
            "<b>Selman's levels of perspective-taking</b>.",
            "<b>Theory of mind</b>: understanding that others have different beliefs; Sally-Anne test (Baron-Cohen et al. 1985: 85% typically developing vs 20% autistic children passed); links to autism.",
            "<b>Mirror neuron system</b> (Rizzolatti): neurons fire both when acting and observing; role in empathy and social cognition.",
        ]),
        (E, [
            "False-belief tasks may test language/memory rather than ToM.",
            "Mirror neuron evidence in humans is indirect.",
        ]),
        (W, [
            "Define theory of mind and link it explicitly to deficits in autism, rather than describing Sally-Anne at length.",
        ]),
    ], keys=[("Theory of mind", "Understanding others' mental states."), ("Mirror neurons", "Neurons that fire when acting and when observing others.")],
       mistakes=["Long descriptions of Sally-Anne without explanation of ToM."]),
]
