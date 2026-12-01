
# Convert implications and biconditionals
def eliminate_implications(expr):
    if isinstance(expr, str):
        return expr

    op = expr[0]

    if op == "not":
        return ("not", eliminate_implications(expr[1]))

    a = eliminate_implications(expr[1])
    b = eliminate_implications(expr[2])

    if op == "implies":
        return ("or", ("not", a), b)

    if op == "iff":
        return ("and",
                ("or", ("not", a), b),
                ("or", ("not", b), a))

    return (op, a, b)


# Convert expression into CNF clauses
def to_cnf(expr, neg=False):
    if isinstance(expr, str):
        return [{("~" + expr) if neg else expr}]

    op = expr[0]

    if op == "not":
        return to_cnf(expr[1], not neg)

    a = to_cnf(expr[1], neg)
    b = to_cnf(expr[2], neg)

    if (op == "and" and not neg) or (op == "or" and neg):
        return a + b

    # Distribute OR over AND
    result = []
    for c1 in a:
        for c2 in b:
            result.append(c1 | c2)

    return result


# Negate a literal
def negate(literal):
    if literal.startswith("~"):
        return literal[1:]
    return "~" + literal


# Resolution between two clauses
def resolve(c1, c2):
    resolvents = []

    for literal in c1:
        opposite = negate(literal)

        if opposite in c2:
            new_clause = (c1 - {literal}) | (c2 - {opposite})

            # Ignore tautological clauses
            if not any(negate(x) in new_clause for x in new_clause):
                resolvents.append(frozenset(new_clause))

    return resolvents


# Resolution algorithm
def resolution_prove(kb, query):

    clauses = set()

    # Convert KB into CNF
    for statement in kb:
        expr = eliminate_implications(statement)
        for clause in to_cnf(expr):
            clauses.add(frozenset(clause))

    # Add negation of query
    negated_query = eliminate_implications(("not", query))

    for clause in to_cnf(negated_query):
        clauses.add(frozenset(clause))

    # Apply resolution
    while True:
        new_clauses = set()
        clause_list = list(clauses)

        for i in range(len(clause_list)):
            for j in range(i + 1, len(clause_list)):

                resolvents = resolve(clause_list[i], clause_list[j])

                for resolvent in resolvents:

                    # Empty clause found
                    if len(resolvent) == 0:
                        return True

                    if resolvent not in clauses:
                        new_clauses.add(resolvent)

        if not new_clauses:
            return False

        clauses.update(new_clauses)


# Test Cases
test_cases = [
    (
        ["P"],
        "P"
    ),

    (
        [("implies", "P", "Q"), "P"],
        "Q"
    ),

    (
        [
            ("implies", "P", "Q"),
            ("implies", "Q", "R"),
            "P"
        ],
        "R"
    ),

    (
        [
            ("or", "P", "Q"),
            ("not", "P")
        ],
        "Q"
    ),

    (
        [("implies", "P", "Q")],
        "P"
    )
]


# Execute all test cases
for i, (kb, query) in enumerate(test_cases, 1):

    print("\nTest Case", i)

    print("Knowledge Base:", kb)
    print("Query:", query)

    result = resolution_prove(kb, query)

    if result:
        print("PROVED")
    else:
        print("NOT PROVED")
