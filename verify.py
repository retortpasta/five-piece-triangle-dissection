"""Check the five-piece dissection and the two area inequalities using rationals."""

from fractions import Fraction as F
from itertools import combinations

HEIGHT = F(1, 1000)


def point(x, v):
    """Read (x,v); the physical point is (x, HEIGHT*v)."""
    return F(x), F(v)


O, A, B = point(0, 0), point(1, 0), point(0, 1)
L, M, N, K = [point(0, v) for v in ("1/9", "1/3", "5/9", "2/3")]
U, V, W = [point(x, v) for x, v in (("2/3", "1/3"), ("1/2", "1/2"), ("1/3", "2/3"))]
SOURCE = (O, A, B)
TARGET = (O, point(3, 0), point(0, "1/3"))
SOURCE_PIECES = (
    (O, A, L),
    (A, U, M, L),
    (U, V, N, M),
    (V, W, K, N),
    (W, B, K),
)
# sign, dx, dv represents z -> sign*z + (dx,dv).
MOVES = ((1, 2, 0), (-1, 1, F(1, 3)), (1, 1, -F(1, 3)),
         (-1, 2, F(2, 3)), (1, 0, -F(2, 3)))


def check(condition, error):
    if not condition:
        raise ValueError(error)


def move(vertices, motion):
    sign, dx, dv = motion
    check(sign in (-1, 1), "unexpected motion")
    return tuple((sign * x + dx, sign * v + dv) for x, v in vertices)


TARGET_PIECES = tuple(move(piece, motion) for piece, motion in zip(SOURCE_PIECES, MOVES, strict=True))


def edges(poly):
    return zip(poly, poly[1:] + poly[:1])


def cross(a, b, v):
    return (b[0] - a[0]) * (v[1] - a[1]) - (b[1] - a[1]) * (v[0] - a[0])


def counterclockwise(poly):
    turns = [cross(a, b, v) for a, b in edges(poly) for v in poly if v not in (a, b)]
    check(turns and len(set(poly)) == len(poly), "degenerate polygon")
    if all(t < 0 for t in turns):
        return poly[::-1]
    check(all(t > 0 for t in turns), "polygon is not strictly convex")
    return poly


def area(poly):
    return HEIGHT * abs(sum(x * w - v * u for (x, v), (u, w) in edges(poly))) / 2


def clip(poly, a, b):
    """Intersect a convex polygon with the closed half-plane to the left of ab."""
    result = []
    for p, q in edges(poly):
        start, end = cross(a, b, p), cross(a, b, q)
        if start >= 0:
            result.append(p)
        if start * end < 0:
            t = start / (start - end)
            result.append(tuple(x + t * (y - x) for x, y in zip(p, q)))
    return result


def squared_length(p, q):
    return (p[0] - q[0]) ** 2 + (HEIGHT * (p[1] - q[1])) ** 2


def verify_tiling(board, pieces):
    boundary = counterclockwise(board)
    shapes = tuple(map(counterclockwise, pieces))
    for shape in shapes:
        check(all(cross(a, b, v) >= 0 for a, b in edges(boundary) for v in shape),
              "a piece extends outside its triangle")
    for first, second in combinations(shapes, 2):
        overlap = first
        for a, b in edges(second):
            overlap = clip(overlap, a, b)
        check(area(overlap) == 0, "positive-area intersection between two pieces")
    areas = tuple(map(area, shapes))
    check(sum(areas) == area(board) == HEIGHT / 2, "the pieces do not fill the triangle")
    return areas


def verify_upper_bound():
    source_areas = verify_tiling(SOURCE, SOURCE_PIECES)
    target_areas = verify_tiling(TARGET, TARGET_PIECES)
    fractions = tuple(x / HEIGHT for x in source_areas)
    check(fractions == (F(1, 18), F(2, 9), F(1, 9), F(1, 18), F(1, 18)), "unexpected areas")
    check(source_areas == target_areas, "piece areas differ between the tilings")
    for first, second in zip(SOURCE_PIECES, TARGET_PIECES, strict=True):
        for i, j in combinations(range(len(first)), 2):
            check(squared_length(first[i], first[j]) == squared_length(second[i], second[j]),
                  "motion changes a physical distance")
    print("Both triangles have area 1/2000; five pieces match in pairs with disjoint interiors.")


def source_strip_area(width):
    strip = clip(counterclockwise(SOURCE), point(width, 0), point(width, 1))
    return area(strip)


def verify_lower_bound():
    # The target height at x is h(3-x)/9. Normalize all following areas by h.
    check(TARGET == (O, point(3, 0), point(0, "1/3")), "unexpected target section heights")
    check(HEIGHT > 0, "degenerate physical height")
    diameter_sq = max(squared_length(p, q) for p, q in combinations(SOURCE, 2))
    diameter_upper = F("1.001")
    check(diameter_sq == 1 + HEIGHT**2 < diameter_upper**2, "diameter bound")
    # Four covering intervals, ordered by left endpoint, each have length <= diameter.
    l3_lower, l4_lower = 3 - 2 * diameter_upper, 3 - diameter_upper
    check((l3_lower, l4_lower) == (F(".998"), F("1.999")), "left endpoint bounds")

    s, small_width = F(".02"), F(".02004")
    check(s**2 + HEIGHT**2 < small_width**2, "narrow strip diameter bound")
    narrow_area = source_strip_area(s) / HEIGHT
    check(narrow_area == F(".0198"), "narrow strip area")
    # m_i is the leftmost coordinate of the image of narrow-strip part i,
    # with value 3 if that part is empty. Its normalized area is bounded by
    # small_width*(3-m_i)/9.
    sum_m_upper = 12 - 9 * narrow_area / small_width
    check(sum_m_upper < F("3.11"), "sum of narrow-strip anchor coordinates")
    check(F("3.11") - l3_lower - l4_lower == F(".113") < F(".12"),
          "anchors for both of the first two pieces")

    b, large_width = F(1, 4), F(".251")
    check(b**2 + HEIGHT**2 < large_width**2 and s < b, "wide strip diameter bound")
    wide_area = source_strip_area(b) / HEIGHT
    check(wide_area == F(7, 32), "wide strip area")
    reach = F(".12") + large_width
    check(reach == F(".371"), "first two pieces' collective reach")
    cap12 = reach / 3  # union fits inside [0,reach] times [0,h/3]
    cap34 = large_width * ((3 - l3_lower) + (3 - l4_lower)) / 9
    check((3 - l3_lower, 3 - l4_lower) == (F("2.002"), F("1.001")), "last two target heights")
    check(cap12 + cap34 < wide_area, "wide strip fits inside the four available regions")
    print(f"Wide strip area / h = {wide_area}; four pieces would provide at most {cap12 + cap34}.")


if __name__ == "__main__":
    verify_upper_bound()
    verify_lower_bound()
