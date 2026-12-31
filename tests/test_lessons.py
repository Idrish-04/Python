"""Regression tests for the calculation and example scripts."""
import contextlib
import io
import runpy
import unittest

from lessons.project import calculate_totals
from lessons.project2 import Event, current_users
from Exercises.EX12.ques import random_user_id


class LessonTests(unittest.TestCase):
    def test_basket_tax(self):
        subtotal, tax, total = calculate_totals([("fruit", 2, 5)], 0.1)
        self.assertEqual((subtotal, tax, total), (10, 1, 11))

    def test_events_do_not_mutate_input(self):
        events = [Event("2", "logout", "machine", "a"),
                  Event("1", "login", "machine", "a"),
                  Event("3", "logout", "machine", "missing")]
        original = list(events)
        self.assertEqual(current_users(events), {"machine": set()})
        self.assertEqual(events, original)

    def test_random_id_shape(self):
        value = random_user_id()
        self.assertEqual(len(value), 6)
        self.assertTrue(all(c in "abcdefghijklmnopqrstuvwxyz0123456789" for c in value))

    def test_slope_and_equations(self):
        with contextlib.redirect_stdout(io.StringIO()):
            lesson = runpy.run_path("Exercises/EX11/two.py")
        self.assertEqual(lesson["slope"](2, 1, 1, 3), -2)
        self.assertEqual(lesson["slope"](1, 1, 2, 3), "slope is undefined")
        self.assertEqual(lesson["eq"](0, 2, 4), (-2,))
        self.assertEqual(lesson["eq"](1, -5, 6), (3.0, 2.0))


if __name__ == "__main__":
    unittest.main()
