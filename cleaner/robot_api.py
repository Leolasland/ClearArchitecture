import pure_robot as cleaner
from pure_robot import RobotState, WATER

class Robot:

    def __init__(self, transfer=cleaner.transfer_to_cleaner, state=None):
        self.transfer = transfer
        self.state = state or RobotState(0.0, 0.0, 0.0, WATER)

    def move(self, dist):
        self.state = cleaner.move(self.transfer, dist, self.state)
        return self

    def turn(self, angle):
        self.state = cleaner.turn(self.transfer, angle, self.state)
        return self

    def set_state(self, mode):
        self.state = cleaner.set_state(self.transfer, mode, self.state)
        return self

    def start(self):
        self.state = cleaner.start(self.transfer, self.state)
        return self

    def stop(self):
        self.state = cleaner.stop(self.transfer, self.state)
        return self

    def run(self, code):
        self.state = cleaner.make(self.transfer, code, self.state)
        return self

