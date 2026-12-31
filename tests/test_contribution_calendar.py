import unittest
from scripts.generate_contribution_calendar import level_for, render_svg

class ContributionCalendarTests(unittest.TestCase):
    def setUp(self):
        self.calendar = {"totalContributions": 3, "weeks": [{"contributionDays": [
            {"date":"2026-01-04","weekday":0,"contributionCount":0},
            {"date":"2026-01-05","weekday":1,"contributionCount":1},
            {"date":"2026-01-06","weekday":2,"contributionCount":2},
            {"date":"2026-01-07","weekday":3,"contributionCount":0},
            {"date":"2026-01-08","weekday":4,"contributionCount":0},
            {"date":"2026-01-09","weekday":5,"contributionCount":0},
            {"date":"2026-01-10","weekday":6,"contributionCount":0}
        ]}]}

    def test_level_mapping(self):
        self.assertEqual([level_for(n,4) for n in range(5)], [0,1,2,3,4])

    def test_render_preserves_counts_and_pulses_only_active_cells(self):
        svg = render_svg(self.calendar)
        self.assertIn("3 contributions", svg)
        self.assertIn("2026-01-05: 1 contributions", svg)
        self.assertEqual(svg.count("<animate "), 4)
        self.assertIn("CONTRIBUTION MATRIX", svg)

    def test_zero_activity_has_no_cell_animation(self):
        calendar = {"totalContributions":0,"weeks":[{"contributionDays":[
            {"date":f"2026-01-0{i+4}","weekday":i,"contributionCount":0} for i in range(7)
        ]}]}
        self.assertNotIn("<animate ", render_svg(calendar))

if __name__ == "__main__":
    unittest.main()
