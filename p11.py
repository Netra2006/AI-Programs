
import re

def parse_atom(atom):
    predicate, args = atom.strip().split("(", 1)
    args = args.rstrip(")")
    return predicate.strip(), [x.strip() for x in args.split(",")]


def is_variable(x):
    return x[0].islower()


def unify(atom1, atom2, substitution=None):
    if substitution is None:
        substitution = {}

    p1, args1 = parse_atom(atom1)
    p2, args2 = parse_atom(atom2)

    if p1 != p2 or len(args1) != len(args2):
        return None

    for a, b in zip(args1, args2):
        if a in substitution:
            a = substitution[a]

        if b in substitution:
            b = substitution[b]

        if a == b:
            continue

        if is_variable(a):
            substitution[a] = b
        elif is_variable(b):
            substitution[b] = a
        else:
            return None

    return substitution


def apply_substitution(atom, substitution):
    predicate, args = parse_atom(atom)

    for i in range(len(args)):
        while args[i] in substitution:
            args[i] = substitution[args[i]]

    return predicate + "(" + ", ".join(args) + ")"


def find_matches(premises, known_facts):
    substitutions = [{}]

    for premise in premises:
        updated = []

        for theta in substitutions:
            updated_premise = apply_substitution(premise, theta)

            for fact in known_facts:
                result = unify(updated_premise, fact, theta.copy())

                if result is not None:
                    updated.append(result)

        substitutions = updated

        if not substitutions:
            return []

    return substitutions


def forward_chain(facts, rules, query):
    known_facts = list(facts)
    derived_facts = []

    if any(unify(query, fact) is not None for fact in known_facts):
        return True, derived_facts

    changed = True

    while changed:
        changed = False

        for premises, conclusion in rules:
            substitutions = find_matches(premises, known_facts)

            for theta in substitutions:
                new_fact = apply_substitution(conclusion, theta)

                if new_fact not in known_facts:
                    known_facts.append(new_fact)
                    derived_facts.append(new_fact)
                    changed = True

                    if unify(query, new_fact) is not None:
                        return True, derived_facts

    return False, derived_facts


tests = [
    {
        "facts": ["Human(Socrates)"],
        "rules": [
            (["Human(x)"], "Mortal(x)")
        ],
        "query": "Mortal(Socrates)"
    },

    {
        "facts": ["Parent(John, Mary)"],
        "rules": [
            (["Parent(x, y)"], "Ancestor(x, y)")
        ],
        "query": "Ancestor(John, Mary)"
    },

    {
        "facts": ["Parent(John, Mary)", "Parent(Mary, Alice)"],
        "rules": [
            (["Parent(x, y)"], "Ancestor(x, y)"),
            (["Parent(x, y)", "Ancestor(y, z)"],
             "Ancestor(x, z)")
        ],
        "query": "Ancestor(John, Alice)"
    },

    {
        "facts": ["Student(Ravi)", "Enrolled(Ravi)"],
        "rules": [
            (["Student(x)"], "Person(x)")
        ],
        "query": "Student(Ravi)"
    },

    {
        "facts": ["Human(Plato)"],
        "rules": [
            (["Human(x)"], "Mortal(x)")
        ],
        "query": "Doctor(Plato)"
    }
]


for i, test in enumerate(tests, 1):
    print("\nTest Case", i)

    print("Facts:", test["facts"])
    print("Query:", test["query"])

    proved, derived = forward_chain(
        test["facts"],
        test["rules"],
        test["query"]
    )

    if proved:
        print("PROVED")

        if derived:
            print("Derived Facts:")
            for fact in derived:
                print(fact)
        else:
            print("Reason: Query already exists in the knowledge base.")

    else:
        print("NOT PROVED")
        print("Reason: Query cannot be derived.")
