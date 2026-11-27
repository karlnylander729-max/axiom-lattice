"""Breadth benchmark: the 100 questions of the 2020 PhilPapers Survey.

Source: Bourget & Chalmers, question list as announced in the survey
discussion document (consc.net/ppsurvey.html). Each question is mapped to
the clusters that encode its answers:
- covered: a cluster's positions separate the main answers;
- partial: some answers are encoded, others missing;
- none: no cluster.
Positions are about ideas, never about philosophers.
"Arguments for theism" asks which argument is strongest; the atlas
encodes which arguments succeed. "Other minds" encodes adult humans only
through QUALIA (all views but illusionism keep them) and future AI as
atom Kd (a possible conscious computer).
So the survey's person-relative questions (Wittgenstein, Kant, Plato,
Hume) are replaced by the ideas behind them. `kind` marks the remaining
questions about philosophy itself (meta) rather than argument-shaped ones.

Run: uv run breadth.py
"""

ARGUMENT, META = "argument", "meta"

# (question, status, clusters, kind)
QUESTIONS = [
    ("A priori knowledge", "covered", ["apriori", "language"], ARGUMENT),
    ("Abstract objects", "covered", ["mathematics"], ARGUMENT),
    ("Aesthetic value", "covered", ["aesthetics"], ARGUMENT),
    ("Analytic-synthetic distinction", "covered", ["apriori"], ARGUMENT),
    ("Epistemic justification: internalism/externalism", "covered", ["justification"], ARGUMENT),
    ("External world", "covered", ["idealism", "epistemology"], ARGUMENT),
    ("Free will", "covered", ["freewill"], ARGUMENT),
    ("God", "covered", ["theology"], ARGUMENT),
    ("Knowledge: empiricism/rationalism", "covered", ["apriori"], ARGUMENT),
    ("Knowledge claims", "covered", ["contextualism"], ARGUMENT),
    ("Laws of nature", "covered", ["laws"], ARGUMENT),
    ("Logic: classical/non-classical", "covered", ["logic", "foundations", "truth", "vagueness"], ARGUMENT),
    ("Mental content", "covered", ["language", "intentionality"], ARGUMENT),
    ("Meta-ethics", "covered", ["metaethics"], ARGUMENT),
    ("Metaphilosophy: naturalism", "covered", ["metaphilosophy"], ARGUMENT),
    ("Mind: physicalism", "covered", ["mind"], ARGUMENT),
    ("Moral judgment", "covered", ["metaethics"], ARGUMENT),
    ("Moral motivation", "covered", ["metaethics"], ARGUMENT),
    ("Newcomb's problem", "covered", ["newcomb"], ARGUMENT),
    ("Normative ethics", "covered", ["virtue", "ethics"], ARGUMENT),
    ("Perceptual experience", "covered", ["perception"], ARGUMENT),
    ("Personal identity", "covered", ["identity"], ARGUMENT),
    ("Political philosophy", "covered", ["communitarianism", "selfownership", "justice"], ARGUMENT),
    ("Proper names", "covered", ["reference"], ARGUMENT),
    ("Science: realism", "covered", ["science"], ARGUMENT),
    ("Teletransporter", "covered", ["survival", "identity"], ARGUMENT),
    ("Time: A-theory/B-theory", "covered", ["mctaggart"], ARGUMENT),
    ("Trolley problem (switch)", "covered", ["double_effect"], ARGUMENT),
    ("Truth", "covered", ["truth_theories", "truth"], ARGUMENT),
    ("Zombies", "covered", ["hard_problem", "machine_minds"], ARGUMENT),
    ("Aim of philosophy", "none", [], META),
    ("Eating animals", "covered", ["animals"], ARGUMENT),
    ("Experience machine", "covered", ["hedonism"], ARGUMENT),
    ("Footbridge", "covered", ["ethics", "double_effect"], ARGUMENT),
    ("Gender", "covered", ["gender"], ARGUMENT),
    ("Meaning of life", "covered", ["meaning_of_life"], ARGUMENT),
    ("Philosophical method", "none", [], META),
    ("Philosophical progress", "none", [], META),
    ("Race", "covered", ["race"], ARGUMENT),
    ("Vagueness", "covered", ["vagueness", "composition"], ARGUMENT),
    ("Abortion", "covered", ["abortion"], ARGUMENT),
    ("Aesthetic experience", "covered", ["aesthetic_experience"], ARGUMENT),
    ("Analysis of knowledge", "covered", ["knowledge_analysis"], ARGUMENT),
    ("Arguments for theism", "covered", ["finetuning", "sufficient_reason", "ontological", "moral_argument", "wager"], ARGUMENT),
    ("Belief or credence", "covered", ["credence"], ARGUMENT),
    ("Capital punishment", "covered", ["capital", "punishment"], ARGUMENT),
    ("Causation", "covered", ["causation"], ARGUMENT),
    ("Chinese room", "covered", ["machine_minds"], ARGUMENT),
    ("Concepts: nativism/empiricism", "covered", ["apriori"], ARGUMENT),
    ("Consciousness", "covered", ["mind", "machine_minds", "panpsychism"], ARGUMENT),
    ("Continuum hypothesis", "covered", ["continuum"], ARGUMENT),
    ("Cosmological fine-tuning", "covered", ["finetuning"], ARGUMENT),
    ("Environmental ethics", "covered", ["environment"], ARGUMENT),
    ("Epistemic justification: structure", "covered", ["regress", "justification"], ARGUMENT),
    ("Extended mind", "covered", ["extended_mind"], ARGUMENT),
    ("Foundations of mathematics", "covered", ["foundations", "mathematics"], ARGUMENT),
    ("Gender categories", "covered", ["gender_categories"], ARGUMENT),
    ("Grounds of intentionality", "covered", ["intentionality"], ARGUMENT),
    ("Hard problem of consciousness", "covered", ["hard_problem", "mind"], ARGUMENT),
    ("Human genetic engineering", "covered", ["enhancement"], ARGUMENT),
    ("Skepticism about causation and induction (from: Hume)", "covered", ["necessity", "induction"], ARGUMENT),
    ("Immortality", "covered", ["death"], ARGUMENT),
    ("Interlevel metaphysics", "covered", ["interlevel", "mind"], ARGUMENT),
    ("Transcendental idealism: can we know things as they are in themselves? (from: Kant)", "covered", ["transcendental"], ARGUMENT),
    ("Law: positivism", "covered", ["law"], ARGUMENT),
    ("Material composition", "covered", ["composition"], ARGUMENT),
    ("Metaontology", "covered", ["metaontology"], ARGUMENT),
    ("Method in history of philosophy", "none", [], META),
    ("Method in political philosophy", "covered", ["ideal"], META),
    ("Mind uploading", "covered", ["survival", "identity"], ARGUMENT),
    ("Moral principles", "covered", ["particularism"], ARGUMENT),
    ("Morality (metaethical views)", "covered", ["metaethics"], ARGUMENT),
    ("Normative concepts", "covered", ["normative"], ARGUMENT),
    ("Other minds", "covered", ["other_minds", "conscious_beings", "panpsychism"], ARGUMENT),
    ("Ought implies can", "covered", ["ought_can"], ARGUMENT),
    ("Philosophical knowledge", "none", [], META),
    ("Realism about forms or universals (from: Plato)", "covered", ["forms", "properties"], ARGUMENT),
    ("Politics: capitalism/socialism", "covered", ["capitalism"], ARGUMENT),
    ("Possible worlds", "covered", ["modality"], ARGUMENT),
    ("Principle of sufficient reason", "covered", ["sufficient_reason"], ARGUMENT),
    ("Properties", "covered", ["properties", "forms"], ARGUMENT),
    ("Practical reason", "covered", ["practical_reason", "metaethics"], ARGUMENT),
    ("Propositional attitudes", "covered", ["attitudes"], ARGUMENT),
    ("Propositions", "covered", ["propositions"], ARGUMENT),
    ("Quantum mechanics", "covered", ["quantum"], ARGUMENT),
    ("Race categories", "covered", ["race_categories"], ARGUMENT),
    ("Response to external-world skepticism", "covered", ["skeptic_responses", "epistemology", "language", "contextualism"], ARGUMENT),
    ("Rational disagreement", "covered", ["disagreement"], ARGUMENT),
    ("Semantic content", "covered", ["semantic_content"], ARGUMENT),
    ("Sleeping Beauty", "covered", ["sleeping_beauty"], ARGUMENT),
    ("Spacetime", "covered", ["spacetime"], ARGUMENT),
    ("Statue and lump", "covered", ["coincidence"], ARGUMENT),
    ("Temporal ontology", "covered", ["time_fatalism", "persistence", "mctaggart"], ARGUMENT),
    ("Theory of reference", "covered", ["reference"], ARGUMENT),
    ("Time travel", "covered", ["time_travel"], ARGUMENT),
    ("True contradictions", "covered", ["truth"], ARGUMENT),
    ("Units of natural selection", "covered", ["selection"], ARGUMENT),
    ("Values in science", "covered", ["science_values"], ARGUMENT),
    ("Well-being", "covered", ["wellbeing", "hedonism"], ARGUMENT),
    ("Meaning as use: language games, rule-following (from: Wittgenstein)", "covered", ["rules"], ARGUMENT),
    ("Limits of logic: what can be said vs. only shown (from: Wittgenstein)", "covered", ["saying_showing"], ARGUMENT),
]


def report():
    from collections import Counter
    for kind in (None, ARGUMENT):
        rows = [q for q in QUESTIONS if kind is None or q[3] == kind]
        counts = Counter(q[1] for q in rows)
        label = f"all ({len(rows)})" if kind is None else f"argument-shaped ({len(rows)})"
        print(f"{label}: covered {counts['covered']}, partial {counts['partial']}, "
              f"none {counts['none']}")
    print("\nNot covered (argument-shaped):")
    print(", ".join(q[0] for q in QUESTIONS if q[1] == "none" and q[3] == ARGUMENT))


if __name__ == "__main__":
    report()
