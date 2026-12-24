
import unittest
import math

from main import RoboticArm
from automation import PickAndPlace

class TestRoboticArm(unittest.TestCase):

    def setUp(self):
        self.robot = RoboticArm()

    def test_home_position(self):
        x, y, z = self.robot.end_effector

        self.assertAlmostEqual(x, 150.710678, places=5)
        self.assertAlmostEqual(y, 0, places=5)
        self.assertAlmostEqual(z, 110.710678, places=5)

    def test_horizontal_position(self):
        self.robot.set_angles(0, 0, 0)

        x, y, z = self.robot.end_effector

        self.assertAlmostEqual(x, 180)
        self.assertAlmostEqual(y, 0)
        self.assertAlmostEqual(z, 40)

    def test_base_rotation(self):
        self.robot.set_angles(90, 0, 0)

        x, y, z = self.robot.end_effector

        self.assertAlmostEqual(x, 0)
        self.assertAlmostEqual(y, 180)
        self.assertAlmostEqual(z, 40)

    def test_link_lengths(self):
        self.robot.set_angles(30, 60, -40)

        p = self.robot.joint_positions()

        self.assertAlmostEqual(math.dist(p[1], p[2]), 100)
        self.assertAlmostEqual(math.dist(p[2], p[3]), 80)

    def test_joint_limits(self):
        with self.assertRaises(ValueError):
            self.robot.set_angles(200, 45, 0)

        with self.assertRaises(ValueError):
            self.robot.set_angles(0, 100, 0)

        with self.assertRaises(ValueError):
            self.robot.set_angles(0, 45, 150)

    def test_gripper(self):
        self.robot.close_gripper()
        self.assertTrue(self.robot.gripper_closed)

        self.robot.open_gripper()
        self.assertFalse(self.robot.gripper_closed)

    def test_reset(self):
        self.robot.set_angles(90, 60, -30)
        self.robot.close_gripper()
        self.robot.reset()

        self.assertEqual(self.robot.base_angle, 0)
        self.assertEqual(self.robot.shoulder_angle, 45)
        self.assertEqual(self.robot.elbow_angle, -45)
        self.assertFalse(self.robot.gripper_closed)

class TestAutomation(unittest.TestCase):

    def setUp(self):
        self.auto = PickAndPlace()

    def test_start(self):
        self.auto.start()
        self.assertTrue(self.auto.running)
        self.assertEqual(self.auto.index, 0)

    def test_pick(self):
        self.auto.start()

        for _ in range(self.auto.frames * 3):
            self.auto.step()

        self.assertTrue(self.auto.holding)
        self.assertTrue(self.auto.robot.gripper_closed)

    def test_transport(self):
        self.auto.start()

        for _ in range(self.auto.frames * 5):
            self.auto.step()

        x, y, z = self.auto.robot.end_effector

        self.assertTrue(self.auto.holding)
        self.assertAlmostEqual(self.auto.object_position[0], x)
        self.assertAlmostEqual(self.auto.object_position[1], y)
        self.assertAlmostEqual(self.auto.object_position[2], z-10)

    def test_complete_cycle(self):
        self.auto.start()

        for _ in range(len(self.auto.plan) * self.auto.frames):
            self.auto.step()

        self.assertFalse(self.auto.running)
        self.assertEqual(self.auto.completed, 1)
        self.assertFalse(self.auto.holding)
        self.assertFalse(self.auto.robot.gripper_closed)

        x, y, z = self.auto.object_position

        self.assertAlmostEqual(x, 98.22, places=2)
        self.assertAlmostEqual(y, 140.27, places=2)
        self.assertAlmostEqual(z, 43.50, places=2)

    def test_stop(self):
        self.auto.start()
        self.auto.step()
        self.auto.stop()

        position = self.auto.robot.end_effector

        self.auto.step()

        self.assertFalse(self.auto.running)
        self.assertEqual(self.auto.robot.end_effector, position)

if __name__ == "__main__":
    unittest.main()