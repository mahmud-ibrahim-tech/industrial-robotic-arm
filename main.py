
import math

class RoboticArm:

    def __init__(self):
        self.base_height = 40
        self.link1 = 100
        self.link2 = 80

        self.base_angle = 0
        self.shoulder_angle = 45
        self.elbow_angle = -45

        self.gripper_closed = False

        self.limits = {
            "base": (-180, 180),
            "shoulder": (0, 90),
            "elbow": (-120, 120)
        }

    def set_angles(self, base, shoulder, elbow):
        angles = {
            "base": base,
            "shoulder": shoulder,
            "elbow": elbow
        }

        for joint, angle in angles.items():
            low, high = self.limits[joint]

            if not math.isfinite(angle) or not low <= angle <= high:
                raise ValueError(f"{joint}: Winkel außerhalb der Grenzen")

        self.base_angle = base
        self.shoulder_angle = shoulder
        self.elbow_angle = elbow

    def joint_positions(self):
        b = math.radians(self.base_angle)
        s = math.radians(self.shoulder_angle)
        e = math.radians(self.elbow_angle)

        base = (0, 0, 0)

        shoulder = (0, 0, self.base_height)

        r1 = self.link1 * math.cos(s)

        elbow = (
            r1 * math.cos(b),
            r1 * math.sin(b),
            self.base_height + self.link1 * math.sin(s)
        )

        r2 = r1 + self.link2 * math.cos(s + e)

        gripper = (
            r2 * math.cos(b),
            r2 * math.sin(b),
            elbow[2] + self.link2 * math.sin(s + e)
        )

        return [base, shoulder, elbow, gripper]

    @property
    def end_effector(self):
        return self.joint_positions()[-1]

    def open_gripper(self):
        self.gripper_closed = False

    def close_gripper(self):
        self.gripper_closed = True

    def reset(self):
        self.set_angles(0, 45, -45)
        self.open_gripper()

if __name__ == "__main__":
    robot = RoboticArm()

    x, y, z = robot.end_effector

    print("INDUSTRIAL ROBOTIC ARM")
    print("-" * 40)

    print(f"X: {x:.2f} cm")
    print(f"Y: {y:.2f} cm")
    print(f"Z: {z:.2f} cm")
    print(f"Greifer geschlossen: {robot.gripper_closed}")