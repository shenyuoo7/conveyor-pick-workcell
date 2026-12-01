import unittest

from conveyor_cycle import replay


class ConveyorCycleTest(unittest.TestCase):
    def test_duplicate_sensor_signal_does_not_count_another_part(self):
        output = replay(["present", "present", "vision_found", "place_verified", "present", "clear"])
        self.assertEqual(output["count"], 1)
        self.assertEqual(output["state"], "feeding")
        self.assertEqual(output["actions"], [
            "stop_conveyor", "request_vision", "request_place", "start_conveyor",
        ])

    def test_timeout_requires_operator_reset(self):
        output = replay(["present", "vision_missing", "vision_missing", "timeout", "present"])
        self.assertEqual(output["state"], "fault")
        self.assertEqual(output["count"], 0)
        self.assertNotIn("start_conveyor", output["actions"])
        self.assertEqual(replay(["timeout", "reset"])["state"], "fault")
        self.assertEqual(replay(["timeout", "clear", "reset"])["state"], "feeding")

    def test_pick_or_release_unverified_never_counts(self):
        for events in (["present", "vision_found", "place_failed"],
                       ["present", "vision_found", "timeout", "place_verified"]):
            with self.subTest(events=events):
                output = replay(events)
                self.assertEqual(output["state"], "fault")
                self.assertEqual(output["count"], 0)
