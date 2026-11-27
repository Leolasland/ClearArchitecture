package ru.robot.domain;

public record RobotState(Point position, int angle, CleaningState cleaningState) {

    public static final RobotState INITIAL =
            new RobotState(new Point(0, 0), 0, CleaningState.WATER);

    public RobotState moveBy(int dx, int dy) {
        return new RobotState(position.moveBy(dx, dy), angle, cleaningState);
    }

    public RobotState withAngle(int newAngle) {
        return new RobotState(position, newAngle, cleaningState);
    }

    public RobotState withCleaningState(CleaningState s) {
        return new RobotState(position, angle, s);
    }
}