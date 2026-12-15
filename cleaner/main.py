from cleaner.pure_robot import CleanerRobot, make, RobotState, WATER

messages = []
robot = CleanerRobot(transfer=print)

initial = RobotState(0, 0, 0, WATER)
code = [
    "move 10",
    "turn 90",
    "set soap",
    "start",
    "move 5",
    "stop",
]
result = make(robot, code, initial)
print(result)