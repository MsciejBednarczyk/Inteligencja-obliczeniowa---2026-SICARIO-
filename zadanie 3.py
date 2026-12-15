import time
import openpyxl


def load_distance_matrix(filename):
    wb = openpyxl.load_workbook(filename, data_only=True)
    ws = wb.active
    n = ws.max_row - 1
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


def nearest_neighbor(d, start):
    n = len(d)
    visited = [False] * n
    tour = [start]
    visited[start] = True
    current = start
    for _ in range(n - 1):
        nearest = None
        nearest_dist = None
        for city in range(n):
            if not visited[city] and (nearest_dist is None or d[current][city] < nearest_dist):
                nearest = city
                nearest_dist = d[current][city]
        tour.append(nearest)
        visited[nearest] = True
        current = nearest
    return tour


# Zadanie 3: NN z miasta 1 dla instancji 29 (plik z Teams, dołóż go do folderu)
try:
    d29 = load_distance_matrix("Przykład_TSP_29.xlsx")
    tour29 = nearest_neighbor(d29, 0)
    print("Instancja 29, start miasto 1:")
    print("Trasa (numeracja od 1):", [c + 1 for c in tour29])
    print("Długość:", tour_length(tour29, d29))
except FileNotFoundError:
    print("Brak pliku Przykład_TSP_29.xlsx - pomijam zadanie 3.")

# Część B1: NN z każdego miasta startowego dla instancji 48, 76, 127
instancje = {
    48: "Dane_TSP_48.xlsx",
    76: "Dane_TSP_76.xlsx",
    127: "Dane_TSP_127.xlsx",
}

for rozmiar, plik in instancje.items():
    d = load_distance_matrix(plik)
    n = len(d)

    dlugosci = []
    najlepsza_trasa = None
    najlepsza_dlugosc = None

    start_czas = time.time()
    for start in range(n):
        tour = nearest_neighbor(d, start)
        dlugosc = tour_length(tour, d)
        dlugosci.append(dlugosc)
        if najlepsza_dlugosc is None or dlugosc < najlepsza_dlugosc:
            najlepsza_dlugosc = dlugosc
            najlepsza_trasa = tour
    czas = time.time() - start_czas

    print()
    print(f"Instancja {rozmiar}:")
    print("Min:", min(dlugosci))
    print("Średnia:", sum(dlugosci) / len(dlugosci))
    print("Max:", max(dlugosci))
    print("Czas [s]:", czas)
    print("Najlepsza trasa (numeracja od 1):", [c + 1 for c in najlepsza_trasa])
