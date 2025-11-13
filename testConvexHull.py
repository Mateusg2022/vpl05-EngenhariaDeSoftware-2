# ...existing code...
import unittest
from convexHull import convex_hull

class TestConvexHull(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(convex_hull([]), [])

    def test_single_point(self):
        self.assertEqual(convex_hull([(1.0, 2.0)]), [(1.0, 2.0)])

    def test_two_points(self):
        pts = [(0.0, 0.0), (1.0, 1.0)]
        self.assertCountEqual(convex_hull(pts), pts)

    def test_colinear_vertical(self):
        pts = [(0.0, 0.0), (0.0, 1.0), (0.0, 2.0), (0.0, 1.5)]
        self.assertEqual(convex_hull(pts), [(0.0, 0.0), (0.0, 2.0)])

    def test_triangle(self):
        pts = [(0.0, 0.0), (1.0, 0.0), (0.0, 1.0)]
        hull = convex_hull(pts)
        self.assertCountEqual(hull, pts)
        self.assertEqual(len(hull), 3)

    def test_square_with_interior(self):
        pts = [(0.0, 0.0), (2.0, 0.0), (2.0, 2.0), (0.0, 2.0), (1.0, 1.0), (1.0, 0.5)]
        expected = [(0.0, 0.0), (2.0, 0.0), (2.0, 2.0), (0.0, 2.0)]
        self.assertEqual(convex_hull(pts), expected)

    def test_duplicates(self):
        pts = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0), (1.0, 1.0), (0.0, 0.0)]
        expected = [(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)]
        self.assertEqual(convex_hull(pts), expected)

    def test_negative_coordinates(self):
        pts = [(-1.0, -1.0), (-1.0, 1.0), (1.0, 1.0), (1.0, -1.0), (0.0, 0.0)]
        expected = [(-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0)]
        self.assertEqual(convex_hull(pts), expected)

    def test_convex_hexagon_with_interior(self):
        hexagon = [
            (0.0, 1.0),
            (0.866, 0.5),
            (0.866, -0.5),
            (0.0, -1.0),
            (-0.866, -0.5),
            (-0.866, 0.5),
        ]
        pts = hexagon + [(0.0, 0.0), (0.1, 0.0), (-0.1, 0.0)]
        self.assertCountEqual(convex_hull(pts), hexagon)

    def test_input_order_independence(self):
        import random
        pts = [(0.0, 0.0), (2.0, 0.0), (2.0, 2.0), (0.0, 2.0), (1.0, 1.0)]
        shuffled = pts[:]
        random.seed(0)
        random.shuffle(shuffled)
        expected = [(0.0, 0.0), (2.0, 0.0), (2.0, 2.0), (0.0, 2.0)]
        self.assertEqual(convex_hull(shuffled), expected)