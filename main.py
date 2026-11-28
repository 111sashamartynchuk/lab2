from PIL import Image, ImageDraw

WIDTH = 960
HEIGHT = 540
INPUT_FILE = "DS4.txt"
HULL_DATASET_FILE = "convex_hull.txt"
RESULT_COMBINED_FILE = "result.png"
RESULT_HULL_ONLY_FILE = "hull_only.png"


def cross(o, a, b):
    """Векторний добуток OA x OB для визначення напрямку повороту."""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def find_convex_hull(points):
    """Знаходження опуклої оболонки алгоритмом Ендрю (Monotone Chain)."""
    unique_points = sorted(set(points))
    if len(unique_points) <= 1:
        return unique_points

    # Нижня частина оболонки
    lower = []
    for p in unique_points:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)

    # Верхня частина оболонки
    upper = []
    for p in reversed(unique_points):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)

    return lower[:-1] + upper[:-1]


def to_screen(point):
    """Переведення координат: (0; 0) у нижньому лівому куті, Y вгору."""
    x, y = point
    return x, HEIGHT - 1 - y

points = []
with open(INPUT_FILE, "r", encoding="utf-8") as file:
    for line in file:
        parts = line.strip().split()
        if len(parts) >= 2:
            points.append((int(parts[0]), int(parts[1])))

hull = find_convex_hull(points)

with open(HULL_DATASET_FILE, "w", encoding="utf-8") as file:
    for x, y in hull:
        file.write(f"{x} {y}\n")

# Створення зображення: точки вихідного датасету + синя опукла оболонка
img_combined = Image.new("RGB", (WIDTH, HEIGHT), "white")
draw_combined = ImageDraw.Draw(img_combined)

for p in points:
    sx, sy = to_screen(p)
    if 0 <= sx < WIDTH and 0 <= sy < HEIGHT:
        draw_combined.point((sx, sy), fill="black")

hull_screen = [to_screen(p) for p in hull]
if len(hull_screen) >= 2:
    draw_combined.line(hull_screen + [hull_screen[0]], fill="blue", width=2)

img_combined.save(RESULT_COMBINED_FILE)

# Створення окремого зображення лише з опуклою оболонкою
img_hull = Image.new("RGB", (WIDTH, HEIGHT), "white")
draw_hull = ImageDraw.Draw(img_hull)

if len(hull_screen) >= 2:
    draw_hull.line(hull_screen + [hull_screen[0]], fill="blue", width=2)

img_hull.save(RESULT_HULL_ONLY_FILE)

print(f"Знайдено вершин опуклої оболонки: {len(hull)}")
print(f"Збережено: {HULL_DATASET_FILE}, {RESULT_COMBINED_FILE}, {RESULT_HULL_ONLY_FILE}")