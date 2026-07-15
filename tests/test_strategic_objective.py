import unittest

from domain.strategic_objective import StrategicObjective


class StrategicObjectiveTests(unittest.TestCase):

    def test_create_objective(self):
        obj = StrategicObjective(
            objective_id="replace_salary",
            name="Remplacer progressivement mon salaire",
            purpose="Créer suffisamment d'actifs pour retrouver ma liberté."
        )

        self.assertEqual(obj.progress, 0)
        self.assertFalse(obj.is_completed)

    def test_invalid_progress(self):
        with self.assertRaises(ValueError):
            StrategicObjective(
                objective_id="x",
                name="x",
                purpose="x",
                progress=150
            )


if __name__ == "__main__":
    unittest.main()