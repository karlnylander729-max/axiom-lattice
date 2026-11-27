"""Axioms shared by several clusters."""
from lattice import Axiom

NATONLY = Axiom("NATONLY", "Only natural facts exist (metaphysical naturalism).", "¬Z",
                lambda w: not w["Z"])
