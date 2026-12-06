"""Old-specification papers that still test the current 7182 content.

The legacy AQA Psychology A specification (2180, last examined 2016) had units PSYA1-PSYA4.  PSYA3 and PSYA4 were
optional-topic papers; topics that have left the specification (perception, intelligence and learning, sleep,
media psychology, anomalistic psychology, moral development, psychoanalytic therapies) are filtered out by OFFSPEC.
Each question is matched to the current 7182 topics and kept only if most of its marks fit them.
"""
BOARD = "AQA"
SPEC = "7182"
OLD_SPEC = "AQA Psychology A 2180 (to 2016)"
LAYOUT = "aqa"
SOURCES = [
    ("pmt", "a-level-psychology/aqa-a-unit-1", "PSYA1"),
    ("pmt", "a-level-psychology/aqa-unit-2", "PSYA2"),
    ("pmt", "a-level-psychology/aqa-a-unit-3", "PSYA3"),
    ("pmt", "a-level-psychology/aqa-a-unit-4", "PSYA4"),
]
UNITS = {
    "PSYA1": "Unit 1 · Cognitive psychology, developmental psychology and research methods",
    "PSYA2": "Unit 2 · Biological psychology, social psychology and individual differences",
    "PSYA3": "Unit 3 · Topics in psychology",
    "PSYA4": "Unit 4 · Psychopathology, psychology in action and research methods",
}
OFFSPEC = [
    r"perception|perceptual|depth cues?|visual constanc|face recognition|prosopagnosia|gibson|gregory'?s theory",
    r"intelligence|\biq\b|animal (learning|cognition)|self-recognition|navigation in animals|foraging",
    r"\bsleep (states?|stages?|disorders?|deprivation|walking)|insomnia|narcolepsy|sleepwalking|\brem\b|slow[- ]wave sleep|functions? of sleep|lifespan changes in sleep",
    r"persuasi|advertis|attitude change|celebrit|fandom|hovland|elaboration[- ]likelihood|pro-?social behaviour",
    r"anomalistic|paranormal|psychic|\besp\b|ganzfeld|psychokinesis|\bpsi\b|near[- ]death|out[- ]of[- ]body|coincidence|superstitio|exceptional experience|psychic healing",
    r"\bkohlberg'?s (theory|stages) of moral|moral (understanding|development|reasoning)",
    r"\bect\b|electroconvulsive|psychoanalysis|dream analysis|free association",
    r"anxiety disorder",
    r"(effects?|impact|influence) of day[- ]?care|day[- ]?care (on|and)\b|child ?care practices",                                   # left 7182's attachment topic
    r"therap(y|ies) (used )?(for|in) (treating )?abnormality",               # 7182 has therapies only for phobias, depression, OCD          # PSYA4 option: 7182 keeps phobias and OCD only as Paper 1 topics, questions on 'anxiety disorders' are framed differently
]
# PSYA3/PSYA4 print "Topic: ..." and "Section C ..." headings; Section C's research scenario belongs to the questions after it
HEADINGS = r"^(Section [A-C]\b(?!.*continues)|Topic\s*:)"
SHARED = r"^Section C\b"
# Weights under 2 only break ties between topics of one option (PART_MIN is 2).
# The 7182 keyword lists rely on each Paper 3 option's own section, so name the options for the old papers
EXTRA_KW = {
    "agg-": [(r"aggress|violen", 6)],
    "agg-biological": [(r"genetic|evolution|neural|hormon|group display|etholog", 4)],
    "agg-social": [(r"social psycholog|frustration|deindividuation|social learning", 4), (r"media|computer games|video games|television|films?\b", 8)],
    "agg-institutional": [(r"institutional aggression|prison", 5)],
    "deprivation": [(r"institutional care|institutionali[sz]|romanian|orphan|privation", 8)],
    "strange-situation": [(r"cultural variations?", 8)],
    "depression": [(r"cognitive behavioural therap|\bcbt\b", 4)],
    "eat-": [(r"eating|food|anorexi|bulimi|obes|dieting", 6)],
    "gen-": [(r"\bgender|androgyn|sex[- ]role", 6)],
    "cd-": [(r"cognitive development|theory of mind|social cognition|understanding of others|sense of self", 6)],
    "rel-": [(r"romantic|relationships?\b|attraction|parental investment|sexual selection", 6)],
    "scz-": [(r"schizophreni", 6)],
    "scz-classification": [(r"classification|diagnos|symptoms?|clinical characteristics", 1.5)],
    "scz-explanations": [(r"explanations?\b|genetic|dopamine|family dysfunction", 1.5)],
    "scz-treatments": [(r"therap|treatment|token econom|antipsychotic|drug", 1.5)],
    "rel-theories": [(r"maintenance|breakdown|dissolution|social exchange|equity|investment model", 5)],
    "rel-attraction": [(r"formation|attraction|parental investment|sexual selection|filter theory", 5)],
    "cd-social-cognition": [(r"understanding of others|theory of mind|perspective[- ]taking|sense of self|selman|mirror neuron", 8)],
    "eat-obesity": [(r"obes|dieting", 6)],
    "eat-anorexia": [(r"anorexi|bulimi", 6)],
    "eat-control": [(r"food preference|neural and hormonal|neophobia|taste aversion", 6)],
    "str-": [(r"\bstress", 6)],
    "add-": [(r"addict|gambling|smoking|nicotine|relapse", 6)],
    "for-": [(r"offend|criminal|forensic", 6)],
}
SHARED_TOPICS = "rm-"   # Section C questions sit on one research scenario: they are research-methods questions
