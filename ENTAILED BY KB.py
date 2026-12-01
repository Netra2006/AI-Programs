
import itertools

# Evaluate a propositional expression
def evaluate(expression, assignment):
    if isinstance(expression, str):
        return assignment[expression]

    operator = expression[0]

    if operator == "not":
        return not evaluate(expression[1], assignment)

    elif operator == "and":
        return evaluate(expression[1], assignment) and evaluate(expression[2], assignment)

    elif operator == "or":
        return evaluate(expression[1], assignment) or evaluate(expression[2], assignment)

    elif operator == "implies":
        return not evaluate(expression[1], assignment) or evaluate(expression[2], assignment)

    elif operator == "iff":
        return evaluate(expression[1], assignment) == evaluate(expression[2], assignment)


# Extract all propositional symbols
def extract_symbols(expressions):
    symbols = set()

    def collect(expr):
        if isinstance(expr, str):
            symbols.add(expr)
        else:
            for item in expr[1:]:
                collect(item)

    for expr in expressions:
        collect(expr)

    return sorted(symbols)


# Check entailment
def check_entailment(kb, query):
    symbols = extract_symbols(kb + [query])

    for values in itertools.product([False, True], repeat=len(symbols)):
        assignment = dict(zip(symbols, values))

        kb_value = all(evaluate(statement, assignment) for statement in kb)

        if kb_value:
            query_value = evaluate(query, assignment)

            if not query_value:
                print("NOT ENTAILED")
                print("Counterexample:", assignment)
                return False

    print("ENTAILED")
    return True


# Test Cases
test_cases = [
    ([ "P" ], "P"),

    ([ ("implies", "P", "Q"), "P" ], "Q"),

    ([ ("or", "P", "Q") ], "P"),

    ([ ("and", "P", "Q") ], "Q"),

    ([ ("implies", "P", "Q") ], "P")
]


# Execute all test cases
for i, (kb, query) in enumerate(test_cases, 1):
    print("\nTest Case", i)
    print("Knowledge Base:", kb)
    print("Query:", query)
    check_entailment(kb, query)
