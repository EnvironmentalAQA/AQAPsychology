"""A* deep dives for AQA Psychology 7182: models as animations, stress pathways, statistics and annotated 16-mark answers."""
from _svg import *

# ---------------------------------------------------------------- multi-store model
MSM = svg(820, 330,
    text(60, 165, "Stimuli from|the environment", 12, cls="mu"),
    line(110, 165, 145, 165, "ink"),
    box(225, 165, 150, 120, "", "blue", hl="1"), text(225, 120, "Sensory register", 14, weight="700"),
    text(225, 165, "duration: ¼–2 s", 12), text(225, 185, "capacity: very large", 12), text(225, 205, "coding: modality-specific", 12),
    box(470, 165, 150, 120, "", "orange", hl="2 3"), text(470, 120, "Short-term memory", 14, weight="700"),
    text(470, 165, "duration: ~18–30 s", 12), text(470, 185, "capacity: 7 ± 2 items", 12), text(470, 205, "coding: mainly acoustic", 12),
    box(715, 165, 150, 120, "", "green", hl="4 5"), text(715, 120, "Long-term memory", 14, weight="700"),
    text(715, 165, "duration: up to a lifetime", 12), text(715, 185, "capacity: unlimited", 12), text(715, 205, "coding: mainly semantic", 12),
    g(line(300, 165, 392, 165, "blue", 3), text(346, 150, "attention", 12, weight="700", fill=C["blue"]), mover("M300,165 L392,165", "blue", 6, 1.5), s=2),
    g(path("M450,225 C430,285 510,285 490,228", "orange", 3, arrow=True), text(470, 295, "maintenance rehearsal", 12, weight="700", fill=C["orange"]), s=3),
    g(line(545, 150, 637, 150, "green", 3), text(591, 128, "prolonged|rehearsal", 10, weight="700", fill=C["green"]), mover("M545,150 L637,150", "green", 6, 1.8), s=4),
    g(line(637, 185, 545, 185, "purple", 3), text(591, 200, "retrieval", 12, weight="700", fill=C["purple"]), mover("M637,185 L545,185", "purple", 6, 1.8), s=5),
    g(text(225, 260, "not attended → lost (decay)", 11, fill=C["red"], weight="700"), s=1),
    g(text(560, 262, "not rehearsed → lost|(decay / displacement)", 11, "start", fill=C["red"], weight="700"), s=3),
)
MSM_CAPS = [
    "Information from the senses enters the <b>sensory register</b> (one store for each sense, e.g. iconic and echoic). Most is lost very quickly through decay.",
    "Only information we pay <b>attention</b> to passes into <b>short-term memory</b>.",
    "STM has a limited capacity and duration. <b>Maintenance rehearsal</b> keeps information there; without it, it is lost by <b>decay</b> or <b>displaced</b> by new items.",
    "<b>Prolonged rehearsal</b> transfers information into <b>long-term memory</b>; the more it is rehearsed, the better it is remembered.",
    "To use a long-term memory it must be <b>retrieved</b> back into STM. The model is linear and unitary: each store is a single unit and information flows one way, then back.",
]

# ---------------------------------------------------------------- stress: SAM and HPA
STRESS = svg(820, 420,
    box(410, 40, 220, 44, "Stressor perceived", "red", 14, hl="1"),
    box(410, 115, 220, 44, "Hypothalamus", "purple", 14, s=1, hl="1"),
    # SAM (left)
    text(110, 160, "Acute stress: SAM pathway", 13, weight="700", fill=C["blue"]),
    g(line(330, 125, 220, 195, "blue"), box(200, 220, 230, 44, "Sympathetic nervous system", "blue", 12), s=2, hl="2"),
    g(line(200, 243, 200, 275), box(200, 300, 230, 44, "Adrenal medulla", "blue", 13), s=2),
    g(line(200, 323, 200, 345), box(200, 375, 260, 50, "Adrenaline (+ noradrenaline)|→ fight or flight", "blue", 12), s=3, hl="3"),
    # HPA (right)
    text(700, 160, "Chronic stress: HPA axis", 13, weight="700", fill=C["orange"]),
    g(line(490, 125, 610, 195, "orange"), box(620, 220, 230, 44, "CRH → pituitary gland", "orange", 12), s=4, hl="4"),
    g(line(620, 243, 620, 275), box(620, 300, 230, 44, "ACTH → adrenal cortex", "orange", 12), s=4),
    g(line(620, 323, 620, 345), box(620, 375, 260, 50, "Cortisol: glucose release,|suppresses immune system", "orange", 12), s=5, hl="5"),
    g(path("M750,375 C800,300 790,140 525,115", "green", 2.5, arrow=True, dash="6 4"), text(790, 250, "negative|feedback", 12, weight="700", fill=C["green"]), s=6),
)
STRESS_CAPS = [
    "A stressor is perceived; the <b>hypothalamus</b> recognises the threat and activates two systems.",
    "<b>Sympathomedullary pathway (SAM)</b> (acute stress): the hypothalamus activates the <b>sympathetic branch of the ANS</b>, which stimulates the <b>adrenal medulla</b>.",
    "The adrenal medulla releases <b>adrenaline</b> into the bloodstream: heart rate and blood pressure rise, glucose is released, breathing speeds up and digestion slows. Fight or flight within seconds.",
    "<b>HPA axis</b> (chronic stress): the hypothalamus releases <b>CRH</b>, stimulating the <b>pituitary</b> to release <b>ACTH</b>, which travels in the blood to the <b>adrenal cortex</b>.",
    "The adrenal cortex releases <b>cortisol</b>: a steady supply of glucose (energy) and lower pain sensitivity, but it <b>suppresses the immune system</b> when prolonged.",
    "<b>Negative feedback:</b> high cortisol is detected by the hypothalamus and pituitary, which reduce CRH and ACTH. When the threat passes, the <b>parasympathetic</b> system returns the body to rest.",
]

WMM = svg(820, 330,
    box(410, 60, 260, 60, "Central executive", "purple", 16), text(410, 100, "attention; directs the slave systems; no storage of its own", 11, cls="mu"),
    box(150, 220, 230, 90, "", "blue"), text(150, 195, "Phonological loop", 14, weight="700"),
    text(150, 222, "phonological store (inner ear)", 11), text(150, 242, "articulatory process (inner voice)", 11),
    box(410, 220, 200, 90, "", "teal"), text(410, 195, "Episodic buffer", 14, weight="700"), text(410, 225, "integrates information;|links to LTM (added 2000)", 11),
    box(670, 220, 230, 90, "", "orange"), text(670, 195, "Visuo-spatial sketchpad", 14, weight="700"),
    text(670, 222, "visual cache (form, colour)", 11), text(670, 242, "inner scribe (spatial)", 11),
    line(330, 90, 190, 172, "ink", both=True), line(410, 92, 410, 172, "ink", both=True), line(490, 90, 630, 172, "ink", both=True),
    line(410, 268, 410, 300, "ink", both=True), text(410, 318, "long-term memory", 12, weight="700", fill=C["green"]),
)

DEEP = [
    dict(topic="msm", title="The multi-store model and a top-band 16-marker",
         intro="Top-band answers describe the model <b>accurately and concisely</b> (AO1) and then spend most of their words on <b>effective, elaborated evaluation</b> (AO3) that links evidence back to the model's claims.",
         blocks=[
             ("anim", "Information flow through the multi-store model", MSM, MSM_CAPS),
             ("table", ["Study", "Finding", "What it shows about the MSM"], [
                 ["Baddeley (1966)", "Acoustically similar words confused in immediate recall; semantically similar in recall after 20 min", "STM codes acoustically, LTM semantically: separate stores"],
                 ["Peterson & Peterson (1959)", "Trigram recall fell to about 10% after 18 s of counting backwards", "STM duration is short without rehearsal"],
                 ["Jacobs (1887)", "Mean digit span about 9.3, letter span about 7.3", "STM capacity is limited"],
                 ["Shallice & Warrington (1970), KF", "Damaged STM for verbal information but not visual", "STM is not unitary: challenges the MSM, supports the WMM"],
             ]),
             ("essay", "Describe and evaluate the multi-store model of memory. [16 marks]", [
                 ("The MSM (Atkinson and Shiffrin, 1968) proposes three unitary stores. Information enters the sensory register, where it lasts under half a second for iconic memory. "
                  "Attention transfers it to STM, which has a capacity of about 7 ± 2 items, lasts about 18–30 seconds and codes mainly acoustically. Prolonged rehearsal transfers it to LTM, "
                  "which has unlimited capacity and duration and codes semantically; retrieval brings it back to STM.",
                  "<b>AO1, about 6 marks.</b> Accurate, detailed and uses specialist terms (unitary, attention, prolonged rehearsal, retrieval) without wasting words on study procedures."),
                 ("A strength is research support for separate STM and LTM stores. Baddeley found that participants confused acoustically similar words in an immediate recall task but semantically similar words after 20 minutes. "
                  "This suggests STM and LTM use different coding and are therefore separate stores, as the MSM claims. However, Baddeley used artificial word lists with no personal meaning, "
                  "so the findings may not apply to everyday memories such as faces or events, which limits support for the model.",
                  "<b>AO3 point 1, fully elaborated:</b> evidence → what it shows → link back to the model → a counterpoint that refines it. This structure (PEEL + counter) is what moves an answer into Level 4."),
                 ("A limitation is that STM is not unitary. KF, studied by Shallice and Warrington, had a poor STM for verbal information but could process visual information normally. "
                  "This implies several short-term stores, contradicting the MSM's single STM and supporting the working memory model instead. "
                  "Case studies of brain damage are unique, though, so this conclusion needs confirming with other evidence.",
                  "<b>AO3 point 2:</b> uses a counter-model (WMM) as evaluation, not as extra description. Comparison is credited only when it is used to judge the MSM."),
                 ("A further limitation is that the model overemphasises rehearsal. Craik and Watkins found that elaborative rehearsal (linking to existing knowledge) is needed for long-term storage, "
                  "and people remember many things they never rehearsed. So the MSM's explanation of how information reaches LTM is oversimplified.",
                  "<b>AO3 point 3:</b> a different type of criticism (theoretical, not just evidence-based) shows breadth."),
                 ("Overall, the MSM was influential and its core distinction between STM and LTM is well supported, but its claim that each store is unitary and that rehearsal is the key to transfer is too simple; later models refine rather than replace it.",
                  "<b>Conclusion:</b> a judgement, not a summary. Brief and balanced."),
             ], "Level 4 (13–16): accurate, detailed AO1; thorough, effective evaluation; clear, coherent, well-organised; specialist terminology used effectively. About 70% of the time on AO3."),
             ("pitfalls", [
                 "Writing out study procedures in detail (AO1 is for the model; studies belong in AO3 as evidence).",
                 "“This study lacks ecological validity” with no explanation of <b>why</b> or <b>what it means for the model</b>.",
                 "Describing the WMM at length rather than using it to evaluate the MSM.",
             ]),
             ("check", [
                 ("What is the difference between maintenance and elaborative rehearsal?", "Maintenance repeats information to keep it in STM; elaborative links it to existing knowledge, which leads to LTM storage."),
                 ("Name the three types of LTM.", "Episodic, semantic (both declarative/explicit) and procedural (non-declarative/implicit)."),
             ]),
         ]),
    dict(topic="wmm", title="Working memory model: the diagram you must be able to draw",
         intro="Questions often say <b>“Outline the working memory model” [6]</b>. A labelled diagram plus a short description of each component scores highly.",
         blocks=[
             ("fig", WMM, "Baddeley and Hitch (1974); the episodic buffer was added in 2000."),
             ("table", ["Evidence", "What it shows"], [
                 ["Dual-task studies (Baddeley 1975)", "Two visual tasks interfere with each other; a visual and a verbal task do not: separate slave systems with limited capacity."],
                 ["Word length effect", "Short words are recalled better: the articulatory process holds about 2 seconds of speech."],
                 ["KF (Shallice & Warrington)", "Impaired verbal STM, intact visual STM: separate components."],
             ]),
             ("tip", "The <b>central executive</b> is the model's weakest part: it is vague, and its capacity is never measured. Saying so, with the reason, is a strong AO3 point."),
             ("check", [("Why does doing two visual tasks at once impair performance?", "Both use the visuo-spatial sketchpad, which has a limited capacity.")]),
         ]),
    dict(topic="str-physiology", title="The sympathomedullary pathway and the HPA axis, animated",
         intro="Name every structure and hormone <b>in order</b>. The difference between the acute and chronic response is what separates top answers.",
         blocks=[
             ("anim", "The physiology of stress", STRESS, STRESS_CAPS),
             ("table", ["", "SAM pathway", "HPA axis"], [
                 ["Speed", "Seconds (neural + adrenaline)", "Minutes to hours (hormonal cascade)"],
                 ["Key hormone", "Adrenaline", "Cortisol"],
                 ["Stress type", "Acute", "Chronic"],
                 ["Long-term cost", "Raised blood pressure, damage to blood vessels", "Immunosuppression; links to illness"],
             ]),
             ("model", "Outline the role of the hypothalamic–pituitary–adrenal axis in the stress response.", 6, [
                 "When a stressor is perceived, the hypothalamus releases corticotropin-releasing hormone (CRH) into the bloodstream.",
                 "CRH causes the pituitary gland to release adrenocorticotropic hormone (ACTH).",
                 "ACTH travels in the bloodstream to the adrenal cortex (on the kidneys).",
                 "The adrenal cortex releases cortisol.",
                 "Cortisol gives a steady supply of blood glucose and fatty acids for energy and reduces sensitivity to pain, but suppresses the immune system.",
                 "Negative feedback: the hypothalamus and pituitary detect high cortisol and reduce CRH and ACTH release.",
             ]),
             ("pitfalls", ["Saying the adrenal <b>cortex</b> releases adrenaline (it is the <b>medulla</b>).", "Leaving out the parasympathetic “rest and digest” return."]),
             ("check", [("Kiecolt-Glaser (1984) found lower NK-cell activity in students during exams. What does this show?", "Short-term stress (exams) suppresses the immune system, supporting a link between stress and illness.")]),
         ]),
    dict(topic="rm-inferential", title="Choosing and using a statistical test",
         intro="Exam questions usually give a scenario and ask you to <b>choose and justify</b> a test, then <b>use a critical value</b>. Three questions decide it.",
         blocks=[
             ("flow", ["1. Looking for a <b>difference</b> or a <b>correlation</b>?", "2. Design: <b>related</b> (repeated measures, matched pairs) or <b>unrelated</b> (independent groups)?",
                       "3. Data level: <b>nominal</b>, <b>ordinal</b> or <b>interval</b>?", "Read the test from the table"]),
             ("table", ["", "Unrelated design", "Related design", "Correlation"], [
                 ["Nominal", "Chi-squared", "Sign test", "Chi-squared"],
                 ["Ordinal", "Mann–Whitney", "Wilcoxon", "Spearman's rho"],
                 ["Interval", "Unrelated t-test", "Related t-test", "Pearson's r"],
             ]),
             ("tip", "Mnemonic for the 3 × 3 grid: <b>Carrots Should Come Mashed With Swede Under Roast Potatoes</b> (read row by row)."),
             ("h", "The sign test, worked"),
             ("steps", [
                 ("Data", "12 participants rate mood before and after exercise. 9 improve (+), 2 get worse (−), 1 no change."),
                 ("Calculate S", "Ignore the no-change participant: N = 11. S = the less frequent sign = 2."),
                 ("Critical value", "One-tailed (directional hypothesis), p ≤ 0.05, N = 11: critical value = 2."),
                 ("Decide", "For the sign test, S must be <b>≤</b> the critical value to be significant. 2 ≤ 2, so the result is significant: reject the null hypothesis."),
             ]),
             ("model", "Explain why a researcher would use p ≤ 0.01 rather than p ≤ 0.05.", 2, [
                 "A more stringent level reduces the chance of a Type I error (a false positive).",
                 "Used when the consequences of a wrong conclusion are serious, e.g. testing a new drug, or when the research is controversial.",
             ]),
             ("pitfalls", ["Forgetting to remove no-change scores before counting N.", "Choosing a one-tailed critical value when the hypothesis is non-directional.", "Saying the results “prove” the hypothesis."]),
             ("check", [("A study compares two separate groups' scores on a rating scale. Which test?", "Mann–Whitney: difference, unrelated design, ordinal data (rating scales are ordinal).")]),
         ]),
]
