import math
import unittest

from main import RoboticArm
from automation import PickAndPlace
from visualization import project_point, draw_robot_2d


class TestProjection(unittest.TestCase):
    def test_side_at_zero(self):
        self.assertEqual(project_point((12, 4, 9), 0, "side"), (12, 9))

    def test_side_tracks_base_rotation(self):
        robot = RoboticArm()
        for angle in (-90, 0, 90, 180):
            robot.set_angles(angle, 45, -45)
            u, v = project_point(robot.end_effector, angle, "side")
            self.assertAlmostEqual(u, 150.710678, places=5)
            self.assertAlmostEqual(v, 110.710678, places=5)

    def test_signed_radial_projection(self):
        self.assertAlmostEqual(project_point((-10, 0, 4), 0, "side")[0], -10)

    def test_top_preserves_xy(self):
        self.assertEqual(project_point((12, -4, 9), 90, "top"), (12, -4))

    def test_invalid_view(self):
        with self.assertRaises(ValueError):
            project_point((1, 2, 3), 0, "unknown")

    def test_svg_traces_match_robot(self):
        robot = RoboticArm()
        robot.set_angles(90, 45, -45)
        for view in ("side", "top"):
            fig = draw_robot_2d(robot, view)
            self.assertTrue(all(trace.type == "scatter" for trace in fig.data))
            end = project_point(robot.end_effector, robot.base_angle, view)
            self.assertAlmostEqual(fig.data[3].x[-1], end[0])
            self.assertAlmostEqual(fig.data[3].y[-1], end[1])

    def test_automatic_workpiece_matches_projection(self):
        auto = PickAndPlace()
        auto.start()
        for _ in range(auto.frames * 4):
            auto.step()
        for view in ("side", "top"):
            fig = draw_robot_2d(auto.robot, view, auto)
            piece = next(t for t in fig.data if t.name == "Werkstück")
            expected = project_point(auto.object_position, auto.robot.base_angle, view)
            self.assertAlmostEqual(piece.x[0], expected[0])
            self.assertAlmostEqual(piece.y[0], expected[1])

    def test_gripper_gap_in_top_view(self):
        robot = RoboticArm()
        opened = draw_robot_2d(robot, "top")
        robot.close_gripper()
        closed = draw_robot_2d(robot, "top")
        distance = lambda fig: math.dist((fig.data[4].x[1], fig.data[4].y[1]),
                                         (fig.data[5].x[1], fig.data[5].y[1]))
        self.assertAlmostEqual(distance(opened), 24)
        self.assertAlmostEqual(distance(closed), 6)


if __name__ == "__main__":
    unittest.main()
