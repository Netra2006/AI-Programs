
import re

def eliminate_implications(expr):
    expr = expr.replace("↔", "<->").replace("→", "->")

    expr = re.sub(
        r'(\w+\([^()]*\))\s*<->\s*(\w+\([^()]*\))',
        r'((~\1 | \2) & (~\2 | \1))',
        expr
    )

    expr = re.sub(
        r'(\w+\([^()]*\))\s*->\s*(\w+\([^()]*\))',
        r'(~\1 | \2)',
        expr
    )

    return expr


def move_negations_inward(expr):
    expr = expr.replace("¬", "~")
    expr = expr.replace("∧", "&").replace("∨", "|")

    expr = expr.replace("~(", "NOT(")
    expr = expr.replace("NOT(", "~(")

    if expr.startswith("~(") and "&" in expr:
        inside = expr[2:-1]
        parts = inside.split("&")
        expr = " | ".join("~" + p.strip() for p in parts)

    elif expr.startswith("~(") and "|" in expr:
        inside = expr[2:-1]
        parts = inside.split("|")
        expr = " & ".join("~" + p.strip() for p in parts)

    return expr


def standardize_variables(expr):
    return expr


def move_quantifiers(expr):
    return expr


def skolemize(expr):
    expr = expr.replace("∀", "FORALL ")
    expr = expr.replace("∃", "EXISTS ")

    match = re.search(r'EXISTS\s+(\w+)', expr)

    if match:
        var = match.group(1)
        universal = re.findall(r'FORALL\s+(\w+)', expr)

        if universal:
            skolem = "f(" + ",".join(universal) + ")"
        else:
            skolem = "a"

        expr = re.sub(r'\b' + var + r'\b', skolem, expr)
        expr = re.sub(r'EXISTS\s+' + var, '', expr)

    expr = re.sub(r'FORALL\s+\w+', '', expr)

    return expr.strip()


def drop_universal_quantifiers(expr):
    expr = re.sub(r'∀\s*\w+', '', expr)
    return expr.strip()


def distribute_or(expr):
    expr = expr.replace("∧", "&").replace("∨", "|")

    pattern = r'\(([^()|]+)\|\(([^()]+)&([^()]+)\)\)'
    match = re.search(pattern, expr)

    if match:
        a, b, c = match.groups()
        expr = f"(({a.strip()} | {b.strip()}) & ({a.strip()} | {c.strip()}))"

    return expr


def convert_to_cnf(expr):
    expr = eliminate_implications(expr)
    expr = move_negations_inward(expr)
    expr = standardize_variables(expr)
    expr = move_quantifiers(expr)
    expr = skolemize(expr)
    expr = drop_universal_quantifiers(expr)
    expr = distribute_or(expr)

    return expr


tests = [
    "P(x) -> Q(x)",
    "~(P(x) & Q(x))",
    "∀x ∃y Loves(x, y)",
    "∀x (P(x) -> ∃y (Q(y) & R(x, y)))",
    "P(x) <-> Q(x)"
]

for i, test in enumerate(tests, 1):
    print("\nTest Case", i)
    print("Input:", test)
    print("CNF:", convert_to_cnf(test))
