def solve1(a, l, r):
    present = [False] * 4
    for i in range(l, r + 1):
        if a[i] < 4:
            present[a[i]] = True
    for x in range(4):
        if not present[x]:
            return x
    return 4

def solve():

    t = int(input())

    for _ in range(t):

        n = int(input())
        a = list(map(int, input().split()))

        oparetion = []

        while len(a) > 3:

            zero_hobe = 0 in a

            if zero_hobe:

                position = a.index(0)

                if position == 0:

                    x = solve1(a, 0, 1)
                    oparetion.append((1, 2))
                    a = [x] + a[2:]

                else:

                    x = solve1(a, position - 1, position)
                    oparetion.append((position, position + 1))
                    a = a[:position-1] + [x] + a[position + 1:]

            else:
                
                x = solve1(a, 0, len(a) - 1)
                oparetion.append((1, len(a)))
                a = [x]
                break

            if len(a) == 3:

                p = solve1(a, 0, 1)

                if p != 0 and a[2] != 0:

                    oparetion.append((1, 2))
                    a = [p, a[2]]

                else:

                    q = solve1(a, 1, 2)

                    if a[0] != 0 and q != 0:

                        oparetion.append((2, 3))
                        a = [a[0], q]
                    else:

                        oparetion.append((1, 3))
                        x = solve1(a, 0, 2)
                        a = [x]

            if len(a) == 2:

                x = solve1(a, 0, 1)
                oparetion.append((1, 2))
                a = [x]

        print(len(oparetion))

        for op in oparetion:
            print(op[0], op[1])

solve()
