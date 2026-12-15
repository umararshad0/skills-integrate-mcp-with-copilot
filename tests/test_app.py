import unittest

from src.app import activities


class GitHubSkillsActivityTests(unittest.TestCase):
    def test_github_skills_activity_is_available(self):
        self.assertIn("GitHub Skills", activities)

    def test_github_skills_activity_has_registration_details(self):
        activity = activities["GitHub Skills"]

        self.assertIn("coding", activity["description"].lower())
        self.assertIn("GitHub", activity["description"])
        self.assertIn("schedule", activity)
        self.assertGreater(activity["max_participants"], 0)
        self.assertIsInstance(activity["participants"], list)


if __name__ == "__main__":
    unittest.main()
