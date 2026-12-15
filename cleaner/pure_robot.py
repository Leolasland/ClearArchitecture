import math
from abc import ABC, abstractmethod
from collections import namedtuple
from typing import Callable, Protocol

RobotState = namedtuple("RobotState", "x y angle state")

# режимы работы устройства очистки
WATER = 1
SOAP = 2
BRUSH = 3

STATE_MAP = {
    'water': WATER,
    'soap': SOAP,
    'brush': BRUSH,
}
STATE_NAME = {v: k for k, v in STATE_MAP.items()}


class Transfer(Protocol):
    def __call__(self, message: str) -> None: ...


class Robot(ABC):
    @abstractmethod
    def move(self, dist, state): ...

    @abstractmethod
    def turn(self, turn_angle, state): ...

    @abstractmethod
    def set_state(self, new_internal_state, state): ...

    @abstractmethod
    def start(self, state): ...

    @abstractmethod
    def stop(self, state): ...


class CleanerRobot(Robot):

    def __init__(self, transfer: Transfer):
        self._transfer = transfer  # DI через конструктор

    def move(self, dist, state):
        angle_rads = state.angle * (math.pi / 180.0)
        new_state = RobotState(
            state.x + dist * math.cos(angle_rads),
            state.y + dist * math.sin(angle_rads),
            state.angle,
            state.state,
        )
        self._transfer(f"POS({new_state.x},{new_state.y})")
        return new_state

    def turn(self, turn_angle, state):
        new_state = RobotState(
            state.x,
            state.y,
            state.angle + turn_angle,
            state.state,
        )
        self._transfer(f"ANGLE {new_state.angle}")
        return new_state

    def set_state(self, new_internal_state, state):
        internal = STATE_MAP.get(new_internal_state)
        if internal is None:
            return state
        new_state = RobotState(
            state.x,
            state.y,
            state.angle,
            internal,
        )
        self._transfer(f"STATE {new_internal_state}")
        return new_state

    def start(self, state):
        self._transfer(f"START WITH {STATE_NAME.get(state.state, state.state)}")
        return state

    def stop(self, state):
        self._transfer("STOP")
        return state


def make(robot: Robot, code, state):
    for command in code:
        cmd = command.split(' ')
        if cmd[0] == 'move':
            state = robot.move(int(cmd[1]), state)
        elif cmd[0] == 'turn':
            state = robot.turn(int(cmd[1]), state)
        elif cmd[0] == 'set':
            state = robot.set_state(cmd[1], state)
        elif cmd[0] == 'start':
            state = robot.start(state)
        elif cmd[0] == 'stop':
            state = robot.stop(state)
    return state
