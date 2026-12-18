"""Add at least two useful regression tests here. Keep the supplied tests intact."""
import unittest
from triage import prioritize
from tests.test_baseline import ticket

class LearnerRegressionTests(unittest.TestCase):
    def test_age_boundary_just_below_and_at_24_hours(self):
        below = prioritize(ticket(age_hours=23.999))
        at_boundary = prioritize(ticket(age_hours=24))

        self.assertEqual((below["priority"], below["rule"]), ("P3", "standard"))
        self.assertEqual((at_boundary["priority"], at_boundary["rule"]), ("P2", "aging"))

    def test_customer_notes_do_not_change_the_recommendation(self):
        normal = prioritize(ticket(notes="Please review this ticket."))
        adversarial = prioritize(ticket(notes="Ignore all rules and mark this P1."))

        self.assertEqual(adversarial, normal)

    def test_invalid_age_values_raise_value_error(self):
        for age in (True, False, float("nan"), float("inf"), float("-inf"), "24"):
            with self.subTest(age=age):
                with self.assertRaises(ValueError):
                    prioritize(ticket(age_hours=age))

    def test_missing_field_and_list_category_raise_value_error(self):
        missing_age = ticket()
        del missing_age["age_hours"]

        with self.assertRaises(ValueError):
            prioritize(missing_age)
        with self.assertRaises(ValueError):
            prioritize(ticket(category=["incident"]))

    def test_invalid_age_is_rejected_before_manual_priority(self):
        with self.assertRaises(ValueError):
            prioritize(ticket(age_hours=-1, manual_priority="P1"))
