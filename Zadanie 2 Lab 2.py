import time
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
        row_values = []
        for col in range(2, n + 2):
            value = ws.cell(row=row, column=col).value
            if value is None:
                value = 0
            row_values.append(value)
        d.append(row_values)
    return d


def tour_length(tour, d):
    length = 0
    for i in range(len(tour) - 1):
        length += d[tour[i]][tour[i + 1]]
    length += d[tour[-1]][tour[0]]
    return length


# Zadanie 2.1: ruchy (zwracają nową trasę, pozycje liczone od 0)
def swap(s, i, j):
    t = s[:]
    t[i], t[j] = t[j], t[i]
    return t


def insert(s, i, j):
    t = s[:]
    miasto = t.pop(i)
    t.insert(j, miasto)
    return t


def invert(s, i, j):
    return s[:i] + s[i:j + 1][::-1] + s[j + 1:]


# Zadanie 2.2: całe sąsiedztwo (lista nowych tras)
def sasiedztwo(s, ruch):
    n = len(s)
    wynik = []
    for i in range(n):
        for j in range(n):
            if ruch == "insert" and i != j:
                wynik.append(insert(s, i, j))
            elif ruch == "swap" and i < j:
                wynik.append(swap(s, i, j))
            elif ruch == "invert" and i < j:
                wynik.append(invert(s, i, j))
    return wynik


# Zadanie 2.3: wspinaczka first improvement
def hc(s, d, ruch):
    dlugosc = tour_length(s, d)
    poprawa = True
    while poprawa:
        poprawa = False
        for nowa in sasiedztwo(s, ruch):
            nowa_dlugosc = tour_length(nowa, d)
            if nowa_dlugosc < dlugosc:
                s = nowa
                dlugosc = nowa_dlugosc
                poprawa = True
                break
    return s, dlugosc


# Zadanie 2.4: IHC
def ihc(d, k, ruch):
    n = len(d)
    best = None
    best_dlugosc = None
    for _ in range(k):
        start = list(range(n))
        random.shuffle(start)
        s, dlugosc = hc(start, d, ruch)
        if best_dlugosc is None or dlugosc < best_dlugosc:
            best = s
            best_dlugosc = dlugosc
    return best, best_dlugosc


# test ruchów na [1..7], i=2, j=5 (od 1) -> 1 i 4 (od 0)
t = [1, 2, 3, 4, 5, 6, 7]
print("swap:  ", swap(t, 1, 4))
print("insert:", insert(t, 1, 4))
print("invert:", invert(t, 1, 4))

try:
    d = load_distance_matrix("Przykład_TSP_29 zrobiona.xlsx")
except FileNotFoundError:
    print("Brak pliku Przykład_TSP_29 zrobiona.xlsx - liczę na Dane_TSP_48.xlsx")
    d = load_distance_matrix("Dane_TSP_48.xlsx")
n = len(d)

# Zadanie 2.5: porównanie ruchów, ta sama trasa startowa (ziarno), kilka startów
print()
print("HC first improvement, 5 startów, instancja n =", n)
for ruch in ["swap", "insert", "invert"]:
    wyniki = []
    start_czas = time.time()
    for ziarno in range(1, 6):
        random.seed(ziarno)
        start = list(range(n))
        random.shuffle(start)
        s, dlugosc = hc(start, d, ruch)
        wyniki.append(dlugosc)
    czas = time.time() - start_czas
    print(ruch, "- min:", min(wyniki), "średnia:", sum(wyniki) / len(wyniki), "czas [s]:", round(czas, 2))

print()
print("IHC, k = 10")
for ruch in ["swap", "insert", "invert"]:
    random.seed(1)
    start_czas = time.time()
    s, dlugosc = ihc(d, 10, ruch)
    czas = time.time() - start_czas
    print(ruch, "- długość:", dlugosc, "czas [s]:", round(czas, 2))
    print("Trasa (numeracja od 1):", [c + 1 for c in s])
