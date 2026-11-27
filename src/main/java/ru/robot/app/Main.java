package ru.robot.app;

import ru.robot.command.Command;
import ru.robot.domain.RobotState;
import ru.robot.executor.RobotExecutor;
import ru.robot.parser.CommandParser;

import java.util.List;

public class Main {

    private static final List<String> inputCommands = List.of(
            "move 100",
            "turn -90",
            "set soap",
            "start",
            "move 50",
            "stop");

    public static void main(String[] args) {
        CommandParser parser = new CommandParser();
        RobotExecutor executor = new RobotExecutor(System.out);
        RobotState robotState = RobotState.INITIAL;
        for (String line : inputCommands) {
            if (line.isBlank()) {
                continue;
            }
            try {
                Command command = parser.parse(line);
                robotState = executor.execute(robotState, command);
            } catch (IllegalArgumentException e) {
                System.out.println("Ошибка в команде '" + line + "': " + e.getMessage());
            }
        }
    }
}