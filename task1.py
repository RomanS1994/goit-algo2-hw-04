import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# Створюємо граф
G = nx.DiGraph()

# Додаємо ребра з пропускною здатністю
edges = [
    ("Термінал 1", "Склад 1", 25),
    ("Термінал 1", "Склад 2", 20),
    ("Термінал 1", "Склад 3", 15),

    ("Термінал 2", "Склад 3", 15),
    ("Термінал 2", "Склад 4", 30),
    ("Термінал 2", "Склад 2", 10),

    ("Склад 1", "Магазин 1", 15),
    ("Склад 1", "Магазин 2", 10),
    ("Склад 1", "Магазин 3", 20),

    ("Склад 2", "Магазин 4", 15),
    ("Склад 2", "Магазин 5", 10),
    ("Склад 2", "Магазин 6", 25),

    ("Склад 3", "Магазин 7", 20),
    ("Склад 3", "Магазин 8", 15),
    ("Склад 3", "Магазин 9", 10),

    ("Склад 4", "Магазин 10", 20),
    ("Склад 4", "Магазин 11", 10),
    ("Склад 4", "Магазин 12", 15),
    ("Склад 4", "Магазин 13", 5),
    ("Склад 4", "Магазин 14", 10),
]

# Додаємо всі ребра до графа
for start, end, capacity in edges:
    G.add_edge(start, end, weight=capacity)

# Позиції для малювання графа
pos = {
    "Термінал 1": (0, 2),
    "Термінал 2": (6, 2),

    "Склад 1": (2, 4),
    "Склад 2": (4, 4),
    "Склад 3": (2, 0),
    "Склад 4": (4, 0),

    "Магазин 1": (0, 6),
    "Магазин 2": (1, 6),
    "Магазин 3": (2, 6),

    "Магазин 4": (4, 6),
    "Магазин 5": (5, 6),
    "Магазин 6": (6, 6),

    "Магазин 7": (0, -2),
    "Магазин 8": (1, -2),
    "Магазин 9": (2, -2),

    "Магазин 10": (3.5, -2),
    "Магазин 11": (4.5, -2),
    "Магазин 12": (5.5, -2),
    "Магазин 13": (6.5, -2),
    "Магазин 14": (7.5, -2),
}

# Малюємо граф
plt.figure(figsize=(14, 8))
nx.draw(
    G,
    pos,
    with_labels=True,
    node_size=1800,
    node_color="skyblue",
    font_size=9,
    font_weight="bold",
    arrows=True
)

labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_size=8)

# Відображаємо граф
plt.show()


# Функція для пошуку збільшуючого шляху (BFS)
def bfs(capacity_matrix, flow_matrix, source, sink, parent):
    visited = [False] * len(capacity_matrix)
    queue = deque([source])
    visited[source] = True

    while queue:
        current_node = queue.popleft()

        for neighbor in range(len(capacity_matrix)):
            # Перевірка, чи є залишкова пропускна здатність у каналі
            if not visited[neighbor] and capacity_matrix[current_node][neighbor] - flow_matrix[current_node][neighbor] > 0:
                parent[neighbor] = current_node
                visited[neighbor] = True

                if neighbor == sink:
                    return True

                queue.append(neighbor)

    return False


# Основна функція для обчислення максимального потоку
def edmonds_karp(capacity_matrix, source, sink):
    num_nodes = len(capacity_matrix)
    flow_matrix = [[0] * num_nodes for _ in range(num_nodes)]  # Ініціалізуємо матрицю потоку нулем
    parent = [-1] * num_nodes
    max_flow = 0

    # Поки є збільшуючий шлях, додаємо потік
    while bfs(capacity_matrix, flow_matrix, source, sink, parent):
        # Знаходимо мінімальну пропускну здатність уздовж знайденого шляху
        path_flow = float("Inf")
        current_node = sink

        while current_node != source:
            previous_node = parent[current_node]
            path_flow = min(
                path_flow,
                capacity_matrix[previous_node][current_node] - flow_matrix[previous_node][current_node]
            )
            current_node = previous_node

        # Оновлюємо потік уздовж шляху
        current_node = sink
        while current_node != source:
            previous_node = parent[current_node]
            flow_matrix[previous_node][current_node] += path_flow
            flow_matrix[current_node][previous_node] -= path_flow
            current_node = previous_node

        # Збільшуємо максимальний потік
        max_flow += path_flow

    return max_flow, flow_matrix


# Вершини графа
nodes = [
    "Джерело",
    "Термінал 1",
    "Термінал 2",
    "Склад 1",
    "Склад 2",
    "Склад 3",
    "Склад 4",
    "Магазин 1",
    "Магазин 2",
    "Магазин 3",
    "Магазин 4",
    "Магазин 5",
    "Магазин 6",
    "Магазин 7",
    "Магазин 8",
    "Магазин 9",
    "Магазин 10",
    "Магазин 11",
    "Магазин 12",
    "Магазин 13",
    "Магазин 14",
    "Сток"
]

node_index = {node: i for i, node in enumerate(nodes)}

source = node_index["Джерело"]
sink = node_index["Сток"]

# Матриця пропускної здатності для каналів у мережі
capacity_matrix = [[0] * len(nodes) for _ in range(len(nodes))]

# Додаємо зв'язки від джерела до терміналів
capacity_matrix[node_index["Джерело"]][node_index["Термінал 1"]] = 60
capacity_matrix[node_index["Джерело"]][node_index["Термінал 2"]] = 55

# Додаємо зв'язки з таблиці
for start, end, capacity in edges:
    capacity_matrix[node_index[start]][node_index[end]] = capacity

# Додаємо зв'язки від магазинів до стоку
for i in range(1, 15):
    shop = "Магазин " + str(i)
    shop_index = node_index[shop]

    capacity_matrix[shop_index][sink] = 100

# Обчислюємо максимальний потік
max_flow, flow_matrix = edmonds_karp(capacity_matrix, source, sink)

print("Максимальний потік:", max_flow)

print("\nФактичні потоки:")

# Виводимо фактичні потоки
for i in range(len(nodes)):
    for j in range(len(nodes)):
        if flow_matrix[i][j] > 0 and capacity_matrix[i][j] > 0:
            if nodes[i] != "Джерело" and nodes[j] != "Сток":
                print(nodes[i], "->", nodes[j], ":", flow_matrix[i][j])


# За допомогою алгоритму Едмондса-Карпа було знайдено максимальний потік
# у логістичній мережі. Максимальний потік становить 115 одиниць товару.
#
# Найбільший обсяг товарів проходить через Термінал 1 (60 одиниць),
# тоді як через Термінал 2 проходить 55 одиниць.
#
# У результаті розрахунків найбільше товарів отримали Магазин 7 та Магазин 10
# (по 20 одиниць), а найменше — Магазин 6 (5 одиниць).
#
# Аналіз мережі показав наявність вузьких місць, зокрема маршрутів
# з невеликою пропускною здатністю. Збільшення пропускної здатності
# таких маршрутів дозволить покращити розподіл товарів між магазинами
# та підвищити ефективність логістичної мережі.
#
# Отримані результати підтверджують коректну роботу алгоритму
# максимального потоку для задачі оптимізації логістичної мережі.