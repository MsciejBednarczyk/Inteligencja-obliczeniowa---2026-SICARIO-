import time
import math
import random
import openpyxl


def load_distance_matrix(filename):
    wb = openpyxl.load_workbook(filename, data_only=True)
    ws = wb.active
    n = 0
    while isinstance(ws.cell(row=1, column=n + 2).value, (int, float)):
        n += 1
    d = []
    for row in range(2, n + 2):
        d.append([ws.cell(row=row, column=col).value or 0 for col in range(2, n + 2)])
    return d


def tour_length(tour, d):
    length = 0
    for i in range(len(tour) - 1):
        length += d[tour[i]][tour[i + 1]]
    length += d[tour[-1]][tour[0]]
    return length


def invert(s, i, j):
    return s[:i] + s[i:j + 1][::-1] + s[j + 1:]


# Zadanie 3: SA z ruchem invert (pseudokod z instrukcji)
def sa(s, d, T0, alfa, L, Tmin, rng):
    n = len(s)
    T = T0
    f = tour_length(s, d)
    best, best_f = s[:], f
    while T > Tmin:
        for _ in range(L):
            i, j = sorted(rng.sample(range(n), 2))
            nowa = invert(s, i, j)
            f_nowa = tour_length(nowa, d)
            delta = f_nowa - f
            if delta <= 0 or rng.random() < math.exp(-delta / T):
                s, f = nowa, f_nowa
            if f < best_f:
                best, best_f = s[:], f
        T = alfa * T
    return best, best_f


d = load_distance_matrix("Przykład_TSP_29 zrobiona.xlsx")
n = len(d)
print("Instancja n =", n, "| T0=580, alfa=0.99, L=200, Tmin=0.001")
for ziarno in (1, 2, 3):
    rng = random.Random(ziarno)
    start = list(range(n))
    rng.shuffle(start)
    t0 = time.time()
    best, f = sa(start, d, 580, 0.99, 200, 0.001, rng)
    czas = time.time() - t0
    print(f"ziarno {ziarno}: długość {f}, czas {czas:.2f} s, "
          f"permutacja: {sorted(best) == list(range(n))}")
    print("  trasa (od 1):", [c + 1 for c in best])
