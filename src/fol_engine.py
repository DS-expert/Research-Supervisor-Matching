import re
from collections import defaultdict

class FOLEngine:
    def __init__(self):
        self.facts = []
        self.predicates = defaultdict(list)
        self.rules = []

    def load_kb(self, filepath):
        with open(filepath, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("%"):
                    continue
                self._add_fact(line)
        print(f"Loaded {len(self.facts)} facts.")

    def _add_fact(self, fact_str):
        match = re.match(r'(\w+)\((.*)\)\.', fact_str)
        if not match:
            return
        pred = match.group(1)
        args = self._parse_args(match.group(2))
        self.facts.append((pred, tuple(args)))
        self.predicates[pred].append(tuple(args))

    def _parse_args(self, args_str):
        args = []
        current = ""
        in_quotes = False
        for char in args_str + ",":
            if char == '"':
                in_quotes = not in_quotes
                current += char
            elif char == ',' and not in_quotes:
                args.append(current.strip().strip('"'))
                current = ""
            else:
                current += char
        return args

    def add_rule(self, head, body):
        self.rules.append({"head": head, "body": body})
        print(f"Rule added: {head} :- {', '.join(body)}")

    def query(self, goal, show_trace=True):
        print(f"\n=== Query: {goal} ===")
        results = self._resolve(goal)

        if not results:
            print("No solutions found.")
            return []

        print(f"Found {len(results)} solution(s):\n")
        for i, (binding, trace) in enumerate(results, 1):
            print(f"Solution {i}:")
            for var, val in binding.items():
                print(f"  {var} = {val}")
            if show_trace:
                print("  Proof Trace:")
                for step in trace:
                    print(f"    → {step}")
            print()
        return results

    def _resolve(self, goal):
        # 1. Try direct fact matching first
        direct = self._match_fact(goal)
        if direct:
            return [(b, [f"Matched fact: {goal}"]) for b in direct]

        # 2. Try applying rules
        results = []
        goal_pred = goal.split("(")[0]

        # Extract the specific topic if the query contains one
        specific_topic = None
        if '"' in goal:
            specific_topic = goal.split('"')[1]

        for rule in self.rules:
            head_pred = rule["head"].split("(")[0]
            if head_pred != goal_pred:
                continue

            if head_pred == "WorksOn":
                authored = self.predicates.get("Authored", [])
                has_concept = self.predicates.get("HasConcept", [])

                for work, author in authored:
                    for w, topic, score in has_concept:
                        if w == work:
                            # Important: only keep the requested topic
                            if specific_topic and topic != specific_topic:
                                continue

                            binding = {
                                "Author": author,
                                "Topic": topic,
                                "Work": work,
                                "Score": score
                            }
                            trace = [
                                f"Applied rule: WorksOn(Author, Topic) :- Authored(Work, Author), HasConcept(Work, Topic, Score)",
                                f"Matched Authored({work}, {author})",
                                f"Matched HasConcept({work}, {topic}, {score})"
                            ]
                            results.append((binding, trace))

            elif head_pred == "PotentialSupervisor":
                # Reuse WorksOn results
                works_on_results = self._resolve(f'WorksOn(Author, "{specific_topic}")' if specific_topic else "WorksOn(Author, Topic)")
                for binding, prev_trace in works_on_results:
                    new_trace = [
                        "Applied rule: PotentialSupervisor(Author, Topic) :- WorksOn(Author, Topic)"
                    ] + prev_trace
                    results.append((binding, new_trace))

        return results

    def _match_fact(self, goal):
        match = re.match(r'(\w+)\((.*)\)', goal)
        if not match:
            return []
        pred = match.group(1)
        goal_args = self._parse_goal_args(match.group(2))

        solutions = []
        for fact_args in self.predicates.get(pred, []):
            if len(fact_args) != len(goal_args):
                continue
            binding = {}
            success = True
            for g, f in zip(goal_args, fact_args):
                if g[0] == "const":
                    if g[1] != f:
                        success = False
                        break
                else:
                    var = g[1]
                    if var in binding and binding[var] != f:
                        success = False
                        break
                    binding[var] = f
            if success:
                solutions.append(binding)
        return solutions

    def _parse_goal_args(self, args_str):
        args = []
        current = ""
        in_quotes = False
        for char in args_str + ",":
            if char == '"':
                in_quotes = not in_quotes
                current += char
            elif char == ',' and not in_quotes:
                arg = current.strip()
                if arg.startswith('"') and arg.endswith('"'):
                    args.append(("const", arg.strip('"')))
                else:
                    args.append(("var", arg))
                current = ""
            else:
                current += char
        return args


# --------------------------------------------------
if __name__ == "__main__":
    engine = FOLEngine()
    engine.load_kb("data/knowledge_base.pl")

    # Rules
    engine.add_rule(
        "WorksOn(Author, Topic)",
        ["Authored(Work, Author)", "HasConcept(Work, Topic, Score)"]
    )
    engine.add_rule(
        "PotentialSupervisor(Author, Topic)",
        ["WorksOn(Author, Topic)"]
    )

    print("\n" + "="*60)
    print("FOCUSED SUPERVISOR MATCHING QUERIES")
    print("="*60)

    # Important topics for the project
    important_topics = [
        "Knowledge representation and reasoning",
        "Artificial intelligence",
        "Knowledge graph",
        "Epistemology",
        "Ontology"
    ]

    for topic in important_topics:
        print(f"\n----- Potential Supervisors for topic: {topic} -----")
        engine.query(f'PotentialSupervisor(Author, "{topic}")')

    engine.query('PotentialSupervisor(Author, "Knowledge representation and reasoning")')