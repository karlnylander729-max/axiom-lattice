"""Formula check: a Lean proof must prove exactly the formula the engine uses.

Convention for formula-checked proofs. In a Lean file, a namespace NS has
- `structure Model`: the primitives;
- `def A (m : Model) : Prop` for every atlas atom A the namespace uses;
- `theorem ID (m : Model) : ...` for every atlas axiom ID it proves.
The axiom's proof field is "lean/File.lean: NS.ID".

For each such axiom this module translates the engine's formula into Lean
(atom A ↦ (NS.A m); → ∧ ∨ ¬ keep their meaning and precedence) and asks
Lean to accept, by the axiom's kind in depth.AXIOM_KIND:
- proven: `example (m : NS.Model) : <formula> := NS.ID m`;
- independent: `example : ∃ m : NS.Model, <formula> := NS.ID_can` and
  `example : ∃ m : NS.Model, ¬(<formula>) := NS.ID_cannot` (the
  definitions neither prove nor refute the premise).
So the theorem's statement must be the formula itself, up to unfolding.

Non-vacuity: a proven axiom also needs `theorem ID_atoms` proving that
each of its atoms (sorted by name) can be true in some model:
`(∃ m : NS.Model, NS.A m) ∧ (∃ m : NS.Model, NS.B m) ∧ ...`. Without it
a proof can pass because an atom is impossible in the model (found by
the premise audit: a one-sentence truth model made bivalence false).
Exempt: a formula that is one negated atom (proving the atom impossible
is then the point).
lean/ is a Lake package, so files may import each other.
Run: uv run leancheck.py
"""
import re
import subprocess
import tempfile
from pathlib import Path

from render import atoms_in, parse

HERE = Path(__file__).parent
LAKE = Path.home() / ".elan/bin/lake"


def checked(axiom):
    """(file, namespace) if the axiom uses the formula-checked convention, else None."""
    m = re.fullmatch(r"(lean/\w+\.lean): (\w+)\.(\w+)", axiom.proof or "")
    return (m.group(1), m.group(2)) if m and m.group(3) == axiom.id else None


def lean_formula(formula, ns):
    atoms = atoms_in(parse(formula))
    return re.sub(r"[A-Za-z]+", lambda t: f"({ns}.{t.group(0)} m)" if t.group(0) in atoms else t.group(0),
                  formula)


def example(axiom, ns, kind="proven"):
    f = lean_formula(axiom.formula, ns)
    if kind == "independent":
        return (f"example : ∃ m : {ns}.Model, {f} := {ns}.{axiom.id}_can\n"
                f"example : ∃ m : {ns}.Model, ¬({f}) := {ns}.{axiom.id}_cannot")
    lines = [f"example (m : {ns}.Model) : {f} := {ns}.{axiom.id} m"]
    if not re.fullmatch(r"¬\s*[A-Za-z]+", axiom.formula.strip()):
        lines.append(f"example : {atoms_claim(axiom.formula, ns)} := {ns}.{axiom.id}_atoms")
    return "\n".join(lines)


def atoms_claim(formula, ns):
    """Each atom of the formula can be true in some model."""
    return " ∧ ".join(f"(∃ m : {ns}.Model, {ns}.{a} m)" for a in sorted(atoms_in(parse(formula))))


def build():
    """Compile the Lake package so imports resolve; returns build output on failure."""
    out = subprocess.run([str(LAKE), "build"], cwd=HERE / "lean", capture_output=True, text=True)
    return "" if out.returncode == 0 else out.stdout[-3000:]


def run_lean(source):
    with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False) as f:
        f.write(source)
    out = subprocess.run([str(LAKE), "env", "lean", f.name], cwd=HERE / "lean",
                         capture_output=True, text=True)
    Path(f.name).unlink()
    return out.returncode == 0 and not out.stdout.strip(), out.stdout


def check(axioms, kinds=None):
    """Problems for formula-checked axioms, one Lean run per file.
    kinds: axiom id → kind (default: depth.AXIOM_KIND)."""
    if kinds is None:
        import depth
        kinds = {i: k for i, (k, _) in depth.AXIOM_KIND.items()}
    if failed := build():
        return [f"lake build failed: {failed}"]
    by_file = {}
    for a in axioms:
        if found := checked(a):
            by_file.setdefault(found[0], []).append((a, found[1]))
    problems = []
    for file, items in by_file.items():
        examples = [example(a, ns, kinds.get(a.id, "proven")) for a, ns in items]
        source = (HERE / file).read_text() + "\n" + "\n".join(examples) + "\n"
        ok, out = run_lean(source)
        if not ok:
            problems.append(f"{file}: {out.strip()[:1500]}")
    return problems


if __name__ == "__main__":
    import depth
    axioms = list(depth.all_axioms().values())
    n = sum(bool(checked(a)) for a in axioms)
    found = check(axioms)
    print(f"{n} formula-checked axioms; problems: {len(found)}")
    print("\n".join(found))
