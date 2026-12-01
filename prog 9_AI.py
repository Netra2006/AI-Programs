
# Check whether a term is a variable
def is_variable(term):
    return isinstance(term, str) and term.islower() and term not in ["john", "mary"]


# Apply substitutions to a term
def apply_substitution(term, theta):
    if isinstance(term, str):
        while term in theta:
            term = theta[term]
        return term

    return (term[0],) + tuple(
        apply_substitution(arg, theta) for arg in term[1:]
    )


# Occurs check
def occurs(variable, term, theta):
    term = apply_substitution(term, theta)

    if variable == term:
        return True

    if isinstance(term, tuple):
        return any(occurs(variable, arg, theta) for arg in term[1:])

    return False


# Unification algorithm
def unify(expr1, expr2):

    theta = {}
    equations = [(expr1, expr2)]

    while equations:

        s, t = equations.pop(0)

        s = apply_substitution(s, theta)
        t = apply_substitution(t, theta)

        if s == t:
            continue

        elif is_variable(s):

            if occurs(s, t, theta):
                return None

            theta[s] = t

        elif is_variable(t):

            if occurs(t, s, theta):
                return None

            theta[t] = s

        elif isinstance(s, tuple) and isinstance(t, tuple):

            if s[0] != t[0] or len(s) != len(t):
                return None

            for a, b in zip(s[1:], t[1:]):
                equations.append((a, b))

        else:
            return None

    # Apply final substitutions
    for var in theta:
        theta[var] = apply_substitution(theta[var], theta)

    return theta


# Display terms
def display(term):
    if isinstance(term, tuple):
        return term[0] + "(" + ", ".join(
            display(arg) for arg in term[1:]
        ) + ")"
    return term


# Test Cases
test_cases = [
    (
        ("P", "x", "a"),
        ("P", "b", "y")
    ),

    (
        ("Knows", "John", "x"),
        ("Knows", "y", "Mary")
    ),

    (
        ("f", "x", ("g", "a")),
        ("f", ("g", "y"), ("g", "a"))
    ),

    (
        ("Loves", "x", "x"),
        ("Loves", "John", "Mary")
    ),

    (
        "x",
        ("f", "x")
    )
]


# Execute all test cases
for i, (expr1, expr2) in enumerate(test_cases, 1):

    print("\nTest Case", i)
    print("Expression 1:", display(expr1))
    print("Expression 2:", display(expr2))

    result = unify(expr1, expr2)

    if result is None:
        print("MGU: Not possible")
        print("Result: FAILURE")
    else:
        formatted = {
            var: display(value)
            for var, value in result.items()
        }

        print("MGU:", formatted)
        print("Result: Unification successful.")
