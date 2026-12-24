
from datetime import datetime, timezone
from main import RoboticArm

class PickAndPlace:

    def __init__(self):
        self.robot = RoboticArm()

        self.running = False
        self.completed = 0
        self.index = 0
        self.frame = 0
        self.frames = 12

        self.holding = False
        self.events = []

        self.home = (0, 45, -45)
        self.pick = (-55, 20, -35)
        self.pick_above = (-55, 45, -45)

        self.place = (55, 20, -35)
        self.place_above = (55, 45, -45)

        self.plan = [
            ("Annäherung", self.pick_above, None),
            ("Absenken", self.pick, None),
            ("Greifen", self.pick, "close"),
            ("Anheben", self.pick_above, None),
            ("Transport", self.place_above, None),
            ("Ablegen", self.place, "open"),
            ("Anheben", self.place_above, None),
            ("Rückfahrt", self.home, None)
        ]

        self.start_angles = self.home
        self.object_position = self.pick_position()

    def pick_position(self):
        model = RoboticArm()
        model.set_angles(*self.pick)

        x, y, z = model.end_effector
        return (x, y, z - 10)

    def log(self, message):
        self.events.insert(0, {
            "time": datetime.now(timezone.utc).isoformat(),
            "message": message
        })
        self.events = self.events[:100]

    def current_angles(self):
        return (
            self.robot.base_angle,
            self.robot.shoulder_angle,
            self.robot.elbow_angle
        )

    @property
    def phase(self):
        if self.running:
            return self.plan[self.index][0]

        return "Bereit"

    def start(self):
        if self.running:
            return

        self.robot.reset()
        self.index = 0
        self.frame = 0
        self.holding = False

        self.object_position = self.pick_position()
        self.start_angles = self.current_angles()

        self.running = True
        self.log("Automatik gestartet")

    def stop(self):
        self.running = False
        self.log("Automatik gestoppt")

    def step(self):
        if not self.running:
            return

        name, target, action = self.plan[self.index]

        self.frame += 1
        t = min(1.0, self.frame / self.frames)

        angles = [
            a + (b - a) * t
            for a, b in zip(self.start_angles, target)
        ]

        self.robot.set_angles(*angles)

        if self.holding:
            x, y, z = self.robot.end_effector
            self.object_position = (x, y, z - 10)

        if self.frame >= self.frames:

            if action == "close":
                self.robot.close_gripper()
                self.holding = True

            elif action == "open":
                self.robot.open_gripper()
                self.holding = False

            self.log(name)

            self.index += 1
            self.frame = 0
            self.start_angles = self.current_angles()

            if self.index >= len(self.plan):
                self.running = False
                self.completed += 1
                self.log("Zyklus erfolgreich abgeschlossen")

if __name__ == "__main__":
    automation = PickAndPlace()
    automation.start()

    while automation.running:
        automation.step()

    print("AUTOMATIKTEST")
    print(f"Zyklen: {automation.completed}")
    print(f"Produktposition: {automation.object_position}")
    print("Zyklus abgeschlossen")