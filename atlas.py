"""Build an offline, project-qualified index of reusable Lean declarations."""
import argparse
from collections import Counter, defaultdict
import csv
import io
import json
from pathlib import Path

E = Path("evidence")
A = Path("annotations")
BRIDGES = {"AbcInequalityRationals": "abc + two variants",
           "ExtendedRiemannHypothesis": "ERH for K : Type"}
BRIDGE_URL = "https://math.mit.edu/~drew/alpoge-anon-claude/bridges/index.html"


def table(path):
    with path.open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def tsv(rows):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()


def group(rows, *cols):
    d = defaultdict(list)
    for r in rows:
        d[tuple(r[k] for k in cols)].append(r)
    return d


def require(ok, message):
    if not ok:
        raise ValueError(message)


def validate_annotation(note, allowed):
    keys = {"statement", "project", "symbol", "source", "interpretation", "alternative", "test"}
    require(isinstance(note, dict) and set(note) == keys, "annotation fields")
    require(all(isinstance(v, str) and v.strip() for v in note.values()), "empty field")
    require(note["interpretation"].strip() != note["alternative"].strip(), "duplicate readings")
    key = tuple(note[k] for k in ("statement", "project", "symbol", "source"))
    require(key in allowed, "no matching project, statement, symbol and pinned source")


def probe(s, definitions, roots, p):
    """Emit examples for just one project. Missing components are explicit hypotheses."""
    ours = [r for r in roots if r["project"] == p]
    require(ours, "unknown project")
    imports = sorted({r["module"] for r in ours})
    lines = [f"import {m}" for m in imports] + ["", f"-- Uncompiled consumer test for {p} only."]
    goals = definitions[0]["ordered_goals"].split(" ∧ ")
    known = {}
    for r in ours:
        n, prop = r["theorem"], r["proposition"]
        lines.extend([f"example : {prop} := {n}", f"#print axioms {n}", ""])
        parts = prop.split(" ∧ ")
        require(len(parts) <= 2, "extend projection handling for this binding")
        for i, part in enumerate(parts, 1):
            known[part] = n if len(parts) == 1 else f"{n}.{i}"
    if s + ".Statement" not in known:
        args, terms = [], []
        for i, goal in enumerate(goals, 1):
            if goal not in known:
                args.append(f"(h{i} : {goal})")
            terms.append(known.get(goal, f"h{i}"))
        if args:
            lines.append("-- Conditional assembly. Each h is still required from outside this project.")
        term = terms[0] if len(terms) == 1 else "⟨" + ", ".join(terms) + "⟩"
        lines += ["example " + "".join(a + " " for a in args) + f": {s}.Statement :=", "  " + term, ""]
    if s == "SkolemProblem":
        lines += ["-- Extract the decision predicate from the first conjunct.",
                  "example : SkolemProblem.Arithmetic.Roth.Subspace.SkolemDecidable :=",
                  "  w106464.w765667.1", ""]
    return "\n".join(lines)


class Atlas:
    def __init__(self):
        self.targets = json.loads(Path("proofs.json").read_text())["statements"]
        self.roots = table(E / "roots.tsv")
        self.defs = table(E / "definitions.tsv")
        self.anchors = table(E / "anchors.tsv")
        questions = table(A / "questions.tsv")
        self.questions = {r["statement"]: r["question"] for r in questions}
        require(len(questions) == len(self.questions) == 41 and self.questions.keys() == self.targets.keys(),
                "need one review question per statement")
        observed = Counter((r["statement"], r["project"], r["module"], r["theorem"], r["proposition"])
                           for r in self.roots)
        expected = Counter((s, t["project"], t["module"], b["theorem"], b["proves"])
                           for s, ts in self.targets.items() for t in ts for b in t["bindings"])
        require(observed == expected and len(self.roots) == 59, "theorem manifest mismatch")
        projects = {(s, t["project"]) for s, ts in self.targets.items() for t in ts}
        require(Counter((r["statement"], r["project"]) for r in self.defs) == Counter(projects),
                "definition coverage mismatch")
        self.score_interfaces()
        self.shared = group(self.anchors, "project", "internal")
        self.annotations = []
        allowed = {(r["statement"], r["project"], r["theorem"], r["source"]) for r in self.roots}
        allowed |= {(r["statement"], r["project"], r["internal"], r["source"]) for r in self.anchors}
        self.allowed = allowed
        for f in sorted(A.glob("*.json")):
            note = json.loads(f.read_text())
            validate_annotation(note, allowed)
            self.annotations.append((f, note))
        self.values = [self.value(s) for s in self.targets]

    def score_interfaces(self):
        candidates = table(E / "interface.tsv")
        key = lambda r: (r["project"], r["public"], r["internal"])
        labels = Counter(("project-" + r["project"], r["public"], r["target"]) for r in candidates)
        require(Counter(map(key, self.anchors)) == labels, "anchor mismatch")
        lookup = {("project-" + r["project"], r["public"], r["target"]): r for r in candidates}
        require(len(labels) == 433, "unexpected number of unique anchors")
        delta = []
        for r in self.anchors:
            match = lookup[key(r)]
            r["choices"] = match["joint_candidates"].split(",")
            require(r["internal"] in r["choices"], "anchor absent from decoder list")
            if r["in_names_tsv"] == "0":
                delta.append({k: r[k] for k in ("project", "wrapper", "line", "public", "internal")})
        require(delta == table(E / "edition_delta.tsv") and len(delta) == 138, "reading index mismatch")

    def rows(self, s):
        return tuple([r for r in rows if r["statement"] == s] for rows in (self.defs, self.roots, self.anchors))

    def value(self, s):
        defs, roots, anchors = self.rows(s)
        ts = self.targets[s]
        require(len({(d["ordered_goals"], d["source_sha256"]) for d in defs}) == 1,
                f"inspect nonidentical definitions for {s}")
        goals = defs[0]["ordered_goals"].split(" ∧ ")
        direct = goals == [s + ".Statement"]
        terms = [part for r in roots for part in r["proposition"].split(" ∧ ")]
        require(goals[0] in terms if direct else Counter(goals) == Counter(terms),
                f"missing part of {s}")
        n = len(defs)
        route = "direct" if direct else "local" if n == 1 else "split"
        check = sum(t["MIT_default_kernel_pass"] and t["MIT_paranoid_kernel_pass"] for t in ts)
        delta = [a for a in anchors if a["in_names_tsv"] == "0"]
        return dict(statement=s, route=route, projects=n, wrappers=len(ts), bindings=len(roots),
                    upstream_both_pass=check, other_checker_limits=sum(t["MIT_checker_limit_reported"] for t in ts),
                    consumer_runs=0, parsed=sum(t["parsed_locally_in_previous_experiment"] for t in ts),
                    unique=sum(len(a["choices"]) == 1 for a in anchors), occurrences=len(anchors),
                    extra=len(delta), extra_unique=sum(len(a["choices"]) == 1 for a in delta),
                    shared_symbols=len({(a["project"], a["internal"]) for a in anchors
                                        if self.reach(a) > 1}),
                    external_bridge=BRIDGES.get(s, ""), review_question=self.questions[s])

    def reach(self, a):
        return len({x["statement"] for x in self.shared[a["project"], a["internal"]]})

    def review_queue(self):
        rows = []
        for (p, name), items in self.shared.items():
            sites = sorted({r["statement"] for r in items})
            rows.append(dict(project=p, internal=name, statements=len(sites), uses=",".join(sites),
                             public=",".join(sorted({r["public"] for r in items})),
                             first_source=items[0]["source"]))
        return sorted(rows, key=lambda r: (-r["statements"], r["project"], r["internal"]))

    def probes(self):
        result = {}
        for s in self.targets:
            defs, roots, _ = self.rows(s)
            for d in defs:
                p = d["project"]
                result[Path(p) / (s + ".lean")] = probe(s, defs, roots, p)
        return result

    def page(self):
        lines = [
            "# Reuse guide for 41 statements", "",
            "Click a statement to see its exact proposition, source, reading draft, verification record and review question. "
            "The [machine-readable table](../evidence/value.tsv) also records auxiliary checker limits and the number of shared symbols.", "",
            "## How much work is left?", "",
            "A **direct** result has a binding with the literal type `Name.Statement`. "
            "**Local** requires a named part or a conjunction in one project. **Split** needs parts from multiple projects. "
            "These labels describe the wrapper text. They count differently from MIT’s classification of named parts, "
            "because a wrapper may expose both a full statement and separate parts.", "",
            "The 28 direct and 4 local routes fit one project each. For the 9 split routes we checked that the public "
            "definition files were byte-identical across the relevant projects. Shared source alone cannot make conflicting "
            "imports compatible. The generated Lean examples keep missing parts as explicit hypotheses.", "",
            "All 56 wrappers are linked to upstream checks. The atlas has run **zero** downstream Lean builds. "
            "Two proof exports were parsed locally. A parsed export supports dependency tracing. "
            "Independent verification of the intended mathematical interpretation needs a separate argument.", "",
            "## Which contribution pays off?", "",
            "For a task q and statement s use `V(s,q) = supported units / requested units`. "
            "Choose units before comparing rows. For exact formal reuse count compiled consumers. For graph analysis count "
            "parsed exports. For blinded name recovery count unique correct matches among direct equalities. "
            "A dash means the benchmark has no such example. The **extra** column counts keys absent from the pinned "
            "reading index. See [methods](methods.md) for the sampling limits.", "",
            "For review work, score a project-qualified symbol by the number of distinct statements whose wrappers "
            "mention it. The [review queue](../evidence/review_queue.tsv) ranks all 376 symbols. "
            "54 occur in at least two statements and three occur in three. This counts potential readers of an annotation. "
            "It does not establish that any theorem logically needs that symbol. See the [three worked examples](review.md).", "",
            "| Statement | Route | Bindings | Parsed / exports | Unique / tested | Extra |",
            "|---|---|---:|---:|---:|---:|"]
        for v in self.values:
            s = v["statement"]
            ratio = f"{v['unique']}/{v['occurrences']}" if v["occurrences"] else "—"
            lines.append(f"| [{s}](#{s.lower()}) | {v['route']} | {v['bindings']} | "
                         f"{v['parsed']}/{v['wrappers']} | {ratio} | {v['extra']} |")
        for v in self.values:
            s = v["statement"]
            defs, roots, anchors = self.rows(s)
            lines += ["", "## " + s, "", f"**Review question**  {v['review_question']}", ""]
            if v["external_bridge"]:
                lines += [f"[MIT implication to Formal Conjectures]({BRIDGE_URL}) · {v['external_bridge']}", ""]
            lines += ["| Project | Binding and exact type | Evidence |", "|---|---|---|"]
            for r in roots:
                t = next(t for t in self.targets[s] if (t["project"], t["module"]) == (r["project"], r["module"]))
                d = next(d for d in defs if d["project"] == r["project"])
                lines.append(f"| {r['project']} | [`{r['theorem']}`]({r['source']}) · `{r['proposition']}` | "
                             f"[definition]({d['source']}) · [checks]({t['verification']}) · "
                             f"[draft]({r['edition']}) · [export]({t['solution']}) |")
            if v["other_checker_limits"]:
                lines += ["", f"MIT reports a resource limit in an auxiliary check for {v['other_checker_limits']} "
                          "of these exports. Both listed Lean kernel checks passed."]
            if anchors:
                top = max(anchors, key=self.reach)
                lines += ["", f"Inspect [`{top['public'].split('.')[-1]}`]({top['definition']}) "
                          f"and [its equality to `{top['internal']}`]({top['source']}) in {top['project']}. "
                          f"The internal name appears in wrappers for {self.reach(top)} "
                          f"{'statement' if self.reach(top) == 1 else 'statements'} there."]
            for path, note in self.annotations:
                scoped = (note["project"], note["symbol"])
                if any((r["project"], r["internal"]) == scoped for r in anchors) or note["statement"] == s:
                    lines += ["", f"[Interpretation to test for `{note['symbol']}`](../{path})"]
            lines += ["", "[Back to table](#which-contribution-pays-off)"]
        return "\n".join(lines) + "\n"

    def artifacts(self):
        return {E / "value.tsv": tsv(self.values), E / "review_queue.tsv": tsv(self.review_queue()),
                Path("docs/atlas.md"): self.page()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["build", "check", "show", "probes"])
    parser.add_argument("statement", nargs="?")
    parser.add_argument("--out", type=Path, default=Path("probes"))
    args = parser.parse_args()
    atlas = Atlas()
    if args.action == "show":
        if args.statement not in atlas.targets:
            parser.error("supply a statement name from evidence/value.tsv")
        s = args.statement
        print(json.dumps(next(v for v in atlas.values if v["statement"] == s), indent=2))
        for path, data in atlas.probes().items():
            if path.stem == s:
                print(path, "\n" + data)
        for a in atlas.rows(s)[2]:
            print(a["project"], a["public"], "=", a["internal"], a["source"])
        return
    if args.action == "probes":
        args.out.mkdir(exist_ok=False)
        for path, data in atlas.probes().items():
            dest = args.out / path
            dest.parent.mkdir(exist_ok=True)
            dest.write_text(data)
        print("Generated 53 source probes. None was compiled by this command.")
        return
    for path, content in atlas.artifacts().items():
        if args.action == "build":
            path.write_text(content)
        else:
            require(path.read_text() == content, f"stale {path}, run python3 atlas.py build")
    require(len(atlas.probes()) == 53, "incomplete probes")
    print(f"OK • 41 statements • 53 project/statement pairs • 59 bindings • {len(atlas.annotations)} readings")


if __name__ == "__main__":
    main()
