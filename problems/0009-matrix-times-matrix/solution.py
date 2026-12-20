def matrixmul(a: list[list[int|float]],
              b: list[list[int|float]]) -> list[list[int|float]]:

    if not a or not b or len(a[0]) != len(b):
        return -1

    c = []

    for row in a:
        new_row = []

        for j in range(len(b[0])):
            total = 0

            for k in range(len(b)):
                total += row[k] * b[k][j]

            new_row.append(total)

        c.append(new_row)

    return c