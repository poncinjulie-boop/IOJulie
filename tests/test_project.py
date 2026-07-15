import unittest

from domain.project import Project, ProjectStatus


class ProjectTests(unittest.TestCase):

    def test_create_project(self):

        p = Project(
            project_id="smart_money",
            name="SmartMoneyOS",
            purpose="Construire la plateforme d'investissement.",
            status=ProjectStatus.ACTIVE
        )

        self.assertTrue(p.is_active)
        self.assertFalse(p.is_completed)

    def test_invalid_progress(self):

        with self.assertRaises(ValueError):

            Project(
                project_id="x",
                name="x",
                purpose="x",
                progress=120
            )


if __name__ == "__main__":
    unittest.main()
    