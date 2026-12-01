
def alpha_beta(node, depth, alpha, beta, maximizing_player):

    if depth == 0 or isinstance(node, int):
        return node

    if maximizing_player:
        value = float('-inf')

        for child in node:
            value = max(value, alpha_beta(
                child, depth - 1, alpha, beta, False
            ))

            alpha = max(alpha, value)

            if alpha >= beta:
                break

        return value

    else:
        value = float('inf')

        for child in node:
            value = min(value, alpha_beta(
                child, depth - 1, alpha, beta, True
            ))

            beta = min(beta, value)

            if beta <= alpha:
                break

        return value


def print_tree(node, prefix="", is_last=True, root=True, maximizing=True):

    if root:
        print("MAX" if maximizing else "MIN")
    else:
        print(prefix + ("└── " if is_last else "├── ") +
              ("MIN" if isinstance(node, list) and (maximizing is False) else
               "MAX" if isinstance(node, list) else str(node)))

    if isinstance(node, list):
        new_prefix = prefix + ("    " if is_last else "│   ")

        for i, child in enumerate(node):
            print_tree(
                child,
                new_prefix,
                i == len(node) - 1,
                False,
                not maximizing
            )


def run_test(number, tree, depth, maximizing=True):

    print("\n========== TEST CASE", number, "==========")
    print("\nGame Tree:")

    print_tree(tree, maximizing=maximizing)

    result = alpha_beta(
        tree,
        depth,
        float('-inf'),
        float('inf'),
        maximizing
    )

    print("\nOptimal Value:", result)


tree1 = [3, 5]

tree2 = [4, 2]

tree3 = [[3, 5], [2, 9]]

tree4 = [[5, 6], [3, 9]]

tree5 = [
    [[3, 5], [6, 9]],
    [[1, 2], [7, 8]]
]

run_test(1, tree1, 1)
run_test(2, tree2, 1, False)
run_test(3, tree3, 2)
run_test(4, tree4, 2)
run_test(5, tree5, 3)
