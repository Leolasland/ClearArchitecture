package ru.robot.parser;

import ru.robot.command.*;
import ru.robot.domain.CleaningState;

public final class CommandParser {

    public Command parse(String line) {
        String trimmed = line.trim();
        if (trimmed.isEmpty()) {
            throw new IllegalArgumentException("Пустая строка команды");
        }
        String[] parts = trimmed.split("\\s+");
        String name = parts[0];

        return switch (name) {
            case "move" -> {
                validateArgs(parts, 2);
                yield new MoveCommand(Integer.parseInt(parts[1]));
            }
            case "turn" -> {
                validateArgs(parts, 2);
                yield new TurnCommand(Integer.parseInt(parts[1]));
            }
            case "set" -> {
                validateArgs(parts, 2);
                yield new SetCommand(CleaningState.fromString(parts[1]));
            }
            case "start" -> {
                validateArgs(parts, 1);
                yield new StartCommand();
            }
            case "stop" -> {
                validateArgs(parts, 1);
                yield new StopCommand();
            }
            default -> throw new IllegalArgumentException("Неизвестная команда: '" + name + "'");
        };
    }

    private static void validateArgs(String[] args, int expectedLength) {
        if (args.length != expectedLength) {
            throw new IllegalArgumentException("Wrong number of arguments");
        }
    }
}
