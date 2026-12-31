"""More depth for Paper 1 topics: memory, attachment and psychopathology (merged by build.py)."""
from gen.model import Note

D = "In more depth"
A = "More evaluation (AO3)"

NOTES = [
    Note("msm", [
        (D, [
            "Sensory register: modality-specific stores (iconic – visual, echoic – auditory); very large capacity; duration under half a second; information passes to STM only if attended to.",
            "Peterson and Peterson (1959): trigrams recalled after counting backwards; about 90% recalled after 3 s, under 10% after 18 s – STM duration is short without rehearsal.",
            "Jacobs (1887) digit span: average 9.3 digits and 7.3 letters. Miller (1956): 7 ± 2 items, increased by <b>chunking</b>. Cowan (2001): STM capacity may be closer to 4 chunks.",
            "Baddeley (1966): acoustically similar word lists were harder to recall immediately (STM acoustic); semantically similar lists were harder after 20 minutes (LTM semantic).",
            "Bahrick et al. (1975): 90% accuracy recognising classmates' faces after 15 years; 70% after 48 years.",
        ]),
        (A, [
            "Strength: case studies of brain damage support separate STM and LTM stores (HM could not form new LTMs but STM was intact).",
            "Weakness: <b>artificial stimuli</b> (trigrams, word lists) lack mundane realism, so may not reflect everyday memory.",
            "Weakness: the model presents LTM as one store; Tulving's types of LTM and evidence from Clive Wearing (procedural intact, episodic lost) show it is more complex.",
            "Weakness: the emphasis on <b>maintenance rehearsal</b> is too simple – Craik and Lockhart's levels of processing suggests depth of processing matters more than repetition.",
        ]),
    ], mistakes=["Giving durations or capacities without researchers.", "Saying all information in LTM must be rehearsed."]),

    Note("wmm", [
        (D, [
            "Phonological loop: <b>phonological store</b> (inner ear) holds sounds; <b>articulatory process</b> (inner voice) rehearses them; capacity about 2 seconds of speech (word-length effect: Baddeley et al. 1975).",
            "Visuo-spatial sketchpad: <b>visual cache</b> (form and colour) and <b>inner scribe</b> (spatial relations); capacity about 3–4 objects (Baddeley 2003).",
            "Episodic buffer: temporary store integrating visual, spatial and verbal information with time sequencing; links working memory to LTM; capacity about 4 chunks.",
            "Central executive: supervisory role, allocates attention to slave systems; very limited capacity; does not store information.",
            "Dual-task evidence (Baddeley et al. 1975): participants were slower doing two visual tasks together than a visual and a verbal task – showing separate slave systems competing for the same resource.",
        ]),
        (A, [
            "Strength: KF (Shallice and Warrington 1970) had poor verbal STM but normal visual STM, supporting separate components.",
            "Strength: brain scanning shows different areas active for verbal and visual tasks (Braver et al. 1997: prefrontal cortex for central executive tasks).",
            "Weakness: the central executive is poorly specified; Eslinger and Damasio's patient EVR suggests it has several parts.",
            "Weakness: KF's brain damage may have affected other abilities, so case study evidence is limited.",
        ]),
    ], mistakes=["Saying the central executive stores information.", "Confusing the WMM with the MSM in applied questions."]),

    Note("forgetting", [
        (D, [
            "Interference is more likely when the two memories are <b>similar</b>; McGeoch and McDonald (1931) found the more similar the second word list (synonyms), the worse the recall of the first.",
            "Baddeley and Hitch (1977): rugby players forgot more games when they had played more games since (interference), not because of time passing.",
            "Retrieval failure: <b>encoding specificity principle</b> (Tulving 1983) – cues help if present at encoding and at retrieval.",
            "Context-dependent forgetting: Godden and Baddeley (1975) – divers recalled about 40% fewer words when learning and recall environments differed (land vs underwater).",
            "State-dependent forgetting: Carter and Cassaday (1998) – recall worse when internal state (antihistamine drowsiness) differed between learning and recall.",
        ]),
        (A, [
            "Interference: strong lab support, but stimuli are artificial and the time between learning and recall is short, so it may explain only some everyday forgetting.",
            "Interference effects can be reduced by cues (Tulving and Psotka 1971) – suggesting retrieval failure may be the deeper explanation.",
            "Retrieval failure: practical application – the cognitive interview's context reinstatement.",
            "Retrieval failure: Baddeley (1997) argued real-life contexts rarely differ as much as land vs underwater, so context effects may be weak in daily life.",
        ]),
    ]),
    Note("eyewitness", [
        (D, [
            "Loftus and Palmer (1974) experiment 2: 'smashed' group were more likely to report broken glass a week later (32% vs 14%) – leading questions change the memory itself (substitution explanation), not just the answer (response bias).",
            "Post-event discussion: memory conformity (Gabbert et al. 2003) – 71% of participants reported details they had only heard from a co-witness.",
            "Anxiety: Johnson and Scott (1976) – 49% identified the man with a pen vs 33% the man with a bloody knife (weapon focus). Yuille and Cutshall (1986) – real witnesses to a shooting were very accurate months later, and the most stressed were most accurate. Yerkes–Dodson inverted U explains both.",
            "Enhanced cognitive interview adds social skills: reducing eyewitness anxiety, minimising distractions, asking open questions, speaking slowly.",
        ]),
        (A, [
            "Leading questions research lacks realism: participants watched film clips without emotional involvement (Foster et al. 1994 found real consequences improve accuracy).",
            "Misleading information effects are greater for peripheral details than central details (Sutherland and Hayne 2001).",
            "CI is effective: Köhnken et al. meta-analysis found 41% more correct information, but also more incorrect information; elements are often used separately by police.",
        ]),
    ]),
    Note("caregiver-infant", [
        (D, [
            "Reciprocity: infants and caregivers take turns in interactions; alert phases signal readiness (Feldman and Eidelman 2007). Brazelton (1975) described a 'dance'.",
            "Interactional synchrony: Meltzoff and Moore (1977) – infants of 2–3 weeks imitated facial and hand gestures; Isabella et al. (1989) found more synchrony with better-quality attachment.",
            "Schaffer and Emerson's stages: <b>asocial</b> (0–8 weeks), <b>indiscriminate</b> (2–7 months), <b>specific</b> (around 7 months; stranger and separation anxiety), <b>multiple</b> (29% within a month of the first specific attachment; 87% by 18 months).",
            "Fathers: Grossmann et al. (2002) – quality of fathers' play predicted adolescent attachment; Field (1978) – primary caregiver fathers behave like mothers (more smiling, imitating).",
        ]),
        (A, [
            "Strength: controlled filmed observations with good reliability.",
            "Weakness: infant behaviour (mouth movements, hand gestures) is hard to interpret, so intentionality is unclear.",
            "Weakness: Schaffer and Emerson's sample was working-class families in Glasgow in the 1960s – limited generalisability across cultures and eras.",
        ]),
    ]),
    Note("attachment-explanations", [
        (D, [
            "Lorenz: half of the goslings saw him first and followed him; critical period of a few hours; <b>sexual imprinting</b> – birds later tried to mate with humans.",
            "Harlow: monkeys spent most time with the cloth mother even when only the wire one gave milk; deprived monkeys became aggressive, poor parents, and less sociable – critical period of about 90 days.",
            "Learning theory (Dollard and Miller): food (UCS) → pleasure (UCR); caregiver (NS) paired with food becomes CS; operant – crying is reinforced, caregiver negatively reinforced when crying stops; drive reduction.",
            "Bowlby: attachment is adaptive; social releasers (smiling, crying) trigger caregiving; critical period up to 2.5 years (sensitive period); monotropy – law of continuity and law of accumulated separation; internal working model.",
        ]),
        (A, [
            "Animal studies: findings may not generalise to humans because human attachment is more complex, but they show attachment is not based on food.",
            "Learning theory is challenged by Harlow's and Schaffer and Emerson's findings (many babies attached to someone who did not feed them).",
            "Bowlby: support from Brazelton's work on social releasers; but Schaffer and Emerson found multiple attachments are common, challenging monotropy; the IWM is supported by Bailey et al. (2007).",
        ]),
    ]),
    Note("strange-situation", [
        (D, [
            "Procedure: eight episodes of about 3 minutes, observing proximity seeking, exploration and secure base behaviour, stranger anxiety, separation anxiety and response to reunion.",
            "Secure (Type B): explores using the caregiver as a secure base, moderate separation and stranger anxiety, comforted on reunion. Insecure-avoidant (Type A): explores freely, little separation or stranger anxiety, avoids contact at reunion. Insecure-resistant (Type C): explores little, high stranger and separation anxiety, resists comfort on reunion.",
            "Van IJzendoorn and Kroonenberg (1988): 32 studies, 8 countries; secure most common everywhere (75% in Britain, 50% in China); insecure-avoidant more common in Germany; insecure-resistant more common in Israel, China and Japan; variation within countries was 1.5 times greater than between.",
            "Simonelli et al. (2014): Italy – 50% secure, 36% avoidant, explained by more mothers working long hours.",
        ]),
        (A, [
            "Strength: high inter-rater reliability (Bick et al. 2012 found 94% agreement).",
            "Weakness: <b>culture bias</b> – the test is based on US norms; Japanese infants rarely separated from mothers showed high distress (Takahashi 1990), so they may be wrongly classed as insecure-resistant.",
            "Weakness: a fourth type, disorganised (Main and Solomon 1986), was later added.",
        ]),
    ]),
    Note("deprivation", [
        (D, [
            "Bowlby's maternal deprivation hypothesis: prolonged separation from the mother during the critical period (first 30 months) causes emotional and intellectual damage; affectionless psychopathy.",
            "44 thieves (1944): 14 of 44 thieves were affectionless psychopaths; 12 of those 14 had experienced prolonged separation from their mothers; only 2 of 44 controls had.",
            "Rutter et al. (2011) ERA study: Romanian orphans adopted by British families; those adopted after 6 months showed disinhibited attachment and lower IQ; those adopted before 6 months caught up.",
            "Zeanah et al. (2005): 74% of community controls were securely attached vs 19% of institutionalised children; 44% of institutional group showed disinhibited attachment.",
        ]),
        (A, [
            "Bowlby's evidence was flawed: he did the interviews and diagnoses himself (bias); Rutter distinguished <b>deprivation</b> (loss after attachment) from <b>privation</b> (never formed).",
            "Romanian studies: natural experiments with real-world application, but confounding variables (quality of care, trauma) and long-term effects still unknown.",
        ]),
    ]),
    Note("later-relationships", [
        (D, [
            "Internal working model shapes later relationships with friends, partners and one's own children.",
            "Childhood friendships: Kerns (1994) – securely attached children form better friendships. Bullying: Myron-Wilson and Smith (1998) – avoidant children more likely to be victims, insecure-resistant more likely to be bullies.",
            "Hazan and Shaver (1987): 620 replies to a newspaper 'love quiz'; secure adults had longer, happier relationships; avoidant adults feared intimacy.",
            "Parenting: Bailey et al. (2007) – mothers' attachment to their own mothers predicted their babies' attachment.",
        ]),
        (A, [
            "Most evidence is correlational and retrospective; other factors (temperament, parenting style) may explain both early and later behaviour.",
            "Determinism: the idea that early attachment fixes later life is too strong – the Regensburg study (Becker-Stoll et al. 2008) found no continuity between attachment at age 1 and age 16.",
        ]),
    ]),
    Note("abnormality", [
        (D, [
            "Statistical infrequency: abnormal behaviour is rare (e.g. IQ below 70 for intellectual disability). Limits: some rare traits are desirable (IQ over 130); labelling can harm.",
            "Deviation from social norms: behaviour that breaks unwritten rules (antisocial personality disorder). Limits: cultural relativism; risk of human rights abuses (drapetomania).",
            "Failure to function adequately: cannot cope with everyday life; Rosenhan and Seligman's signs (no longer conforming to interpersonal rules, severe distress, irrational or dangerous behaviour). Limits: judgement subjective; some non-standard lifestyles are not failure.",
            "Deviation from ideal mental health (Jahoda): positive self-attitude, self-actualisation, resisting stress, autonomy, accurate perception of reality, environmental mastery. Limits: culture-bound (Western individualist); sets an unrealistically high standard.",
        ]),
    ]),
    Note("phobias", [
        (D, [
            "Classical conditioning: Little Albert (Watson and Rayner 1920) – a loud noise (UCS) paired with a white rat (NS) produced fear (CR) of the rat (CS), which generalised to similar objects.",
            "Operant maintenance: avoidance reduces anxiety, which is negatively reinforcing, so the phobia is maintained.",
            "Systematic desensitisation: create an anxiety hierarchy; teach relaxation; gradual exposure while relaxed until the phobic stimulus produces relaxation (counterconditioning). Gilroy et al. (2003): SD for spider phobia was more effective than relaxation alone.",
            "Flooding: immediate exposure to the most feared stimulus without escape, until anxiety subsides (extinction); quick and cheap but traumatic and needs informed consent.",
        ]),
        (A, [
            "Two-process model: practical application in exposure therapies; but phobias of snakes and heights may be innate (Seligman's biological preparedness) and not all phobias follow trauma.",
            "SD: suitable for a wide range of patients, including those with learning difficulties; low drop-out.",
            "Flooding: less suitable for social phobias where cognitive factors matter.",
        ]),
    ]),
    Note("depression", [
        (D, [
            "DSM-5 diagnosis: major depressive disorder, persistent depressive disorder, disruptive mood dysregulation disorder, premenstrual dysphoric disorder.",
            "Beck: faulty information processing (attending to negatives), negative self-schemas, and the negative triad.",
            "Ellis: Activating event → irrational Belief (musturbation, 'I-can't-stand-it-itis', utopianism) → Consequence (depression).",
            "CBT: identify and challenge irrational thoughts; patient as scientist; homework; behavioural activation. REBT adds disputing: logical, empirical and pragmatic.",
        ]),
        (A, [
            "Strength: Clark and Beck (1999) found cognitive vulnerabilities preceded depression; Cohen et al. (2019) adolescents with negative thinking were more likely to become depressed.",
            "Weakness: the cognitive approach ignores biological factors and may blame the patient.",
            "CBT: March et al. (2007) – after 36 weeks 81% recovered with CBT, 81% with antidepressants and 86% with both; less suitable for severe depression or those unable to motivate themselves.",
        ]),
    ]),
    Note("ocd", [
        (D, [
            "Characteristics: behavioural (compulsions, avoidance), emotional (anxiety, distress, guilt, depression), cognitive (obsessive thoughts, hypervigilance, insight that thoughts are irrational).",
            "Genetic: candidate genes – <b>SERT</b> (serotonin transporter) and <b>COMT</b>; OCD is <b>polygenic</b> (Taylor 2013: up to 230 genes) and different genes may cause different types (aetiologically heterogeneous).",
            "Neural: low serotonin disrupts mood; abnormal 'worry circuit' (orbitofrontal cortex, thalamus, caudate nucleus) – the caudate nucleus may fail to suppress minor worry signals.",
            "SSRIs (e.g. fluoxetine) block reuptake of serotonin at the presynaptic membrane, so more serotonin remains in the synapse and continues to stimulate the postsynaptic neuron, reducing anxiety. Alternatives: tricyclics (clomipramine), SNRIs.",
        ]),
        (A, [
            "Strength: twin studies (Nestadt et al. 2010) – 68% concordance for MZ twins vs 31% for DZ.",
            "Weakness: environmental risk factors (trauma) and comorbidity with depression complicate the picture.",
            "Drug therapy: Soomro et al. (2009) meta-analysis found SSRIs more effective than placebo; cost-effective and non-disruptive, but side effects (indigestion, blurred vision, loss of libido) and relapse when stopped.",
            "Linking SERT to SSRIs: if a SERT mutation increases serotonin reuptake, SSRIs that block reuptake should help – support for the biological approach.",
        ]),
    ]),
]
