import math

class Translation2d:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def distance(self, other: 'Translation2d') -> float:
        return math.hypot(self.x - other.x, self.y - other.y)
    
    def rotate(self, rotation: 'Rotation2d') -> 'Translation2d':
        cos_angle = rotation.cos()
        sin_angle = rotation.sin()
        return Translation2d(
            self.x * cos_angle - self.y * sin_angle,
            self.x * sin_angle + self.y * cos_angle
        )
    
    def getAngle(self) -> 'Rotation2d':
        return Rotation2d(math.atan2(self.y, self.x))
    
    def magnitude(self) -> float:
        return math.hypot(self.x, self.y)

    def __add__(self, other: 'Translation2d') -> 'Translation2d':
        return Translation2d(self.x + other.x, self.y + other.y)

    def __sub__(self, other: 'Translation2d') -> 'Translation2d':
        return Translation2d(self.x - other.x, self.y - other.y)

class Rotation2d:
    def __init__(self, radians: float):
        self.radians = radians

    def cos(self) -> float:
        return math.cos(self.radians)

    def sin(self) -> float:
        return math.sin(self.radians)

    def tan(self) -> float:
        return math.tan(self.radians)

    def __add__(self, other: 'Rotation2d') -> 'Rotation2d':
        return Rotation2d(self.radians + other.radians)

    def __sub__(self, other: 'Rotation2d') -> 'Rotation2d':
        return Rotation2d(self.radians - other.radians)
    
    def toDegrees(self) -> float:
        return math.degrees(self.radians)
    
    @staticmethod
    def fromDegrees(degrees: float) -> 'Rotation2d':
        return Rotation2d(math.radians(degrees))

class Pose2d:
    def __init__(self, translation: Translation2d, rotation: Rotation2d):
        self.translation = translation
        self.rotation = rotation