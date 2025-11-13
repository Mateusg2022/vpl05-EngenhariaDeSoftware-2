# ...existing code...
from typing import List, Tuple

Point = Tuple[float, float]

def _cross(o: Point, a: Point, b: Point) -> float:
    """Produto vetorial (OA x OB). >0 = esquerda, <0 = direita, 0 = colinear."""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def convex_hull(points: List[Point]) -> List[Point]:
    """
    Calcula o convex hull (fecho convexo) de um conjunto de pontos.
    Retorna os vértices na ordem anti-horária, sem repetir o primeiro ponto no final.
    """
    pts = sorted(set(points))
    if len(pts) <= 1:
        return pts[:]
    
    lower: List[Point] = []
    for p in pts:
        while len(lower) >= 2 and _cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)

    upper: List[Point] = []
    for p in reversed(pts):
        while len(upper) >= 2 and _cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)

    hull = lower[:-1] + upper[:-1]
    return hull

if __name__ == "__main__":
    import sys
    import os

    def read_points_from_file(path: str) -> List[Point]:
        pts: List[Point] = []
        with open(path, "r") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.replace(",", " ").split()
                if len(parts) < 2:
                    continue
                try:
                    x = float(parts[0])
                    y = float(parts[1])
                except ValueError:
                    continue
                pts.append((x, y))
        return pts

    path = sys.argv[1] if len(sys.argv) > 1 else "points.txt"
    if not os.path.exists(path):
        print(f"Arquivo '{path}' não encontrado.")
        sys.exit(1)

    points = read_points_from_file(path)
    if not points:
        print("Nenhum ponto válido encontrado no arquivo.")
        sys.exit(1)

    print("Pontos lidos:", points)
    print("Convex hull:", convex_hull(points))