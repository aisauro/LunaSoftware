from geometry import Pose2d

class Drivetrain:
    def tank_drive(self, left: float, right: float):
        pass
    # Rotation is positive for counter-clockwise
    def drive(self, speed: float, rotation: float):
        self.tank_drive(speed - rotation, speed + rotation)
    def stop(self):
        self.tank_drive(0.0, 0.0)
    def get_pose(self) -> Pose2d:
        pass
        