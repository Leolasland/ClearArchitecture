import math
from dataclasses import dataclass

WATER, SOAP, BRUSH = 1, 2, 3
STATE_MAP = {'water': WATER, 'soap': SOAP, 'brush': BRUSH}

@dataclass(frozen=True)
class RobotState:
    x: float
    y: float
    angle: int
    cleaning_mode: str

def move(transfer, distance: int, state: RobotState) -> RobotState:
    new_angle = math.radians(state.angle)

    new_x = round(state.x + distance * math.cos(new_angle))
    new_y = round(state.y + distance * math.sin(new_angle))

    new_state = RobotState(
        x=new_x,
        y=new_y,
        angle=state.angle,
        cleaning_mode=state.cleaning_mode
    )

    transfer(f"POS {int(new_state.x)},{int(new_state.y)}")
    return new_state

def turn(transfer, angle: int, state: RobotState) -> RobotState:
    new_state = RobotState(
        x=state.x,
        y=state.y,
        angle=state.angle + angle,
        cleaning_mode=state.cleaning_mode
    )

    transfer(f"ANGLE {new_state.angle}")
    return new_state


def set_state(transfer, mode: str, state: RobotState) -> RobotState:
    if STATE_MAP.get(mode) is None:
        return state
    new_state = RobotState(
        x=state.x,
        y=state.y,
        angle=state.angle,
        cleaning_mode=mode
    )

    transfer(f"STATE {new_state.cleaning_mode}")
    return new_state

def start(transfer, state: RobotState) -> RobotState:
    transfer(f"START WITH {state.cleaning_mode}")
    return state

def stop(transfer, state: RobotState) -> RobotState:
    transfer(f"STOP")
    return state
