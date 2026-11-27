package ru.robot.command;

import ru.robot.domain.CleaningState;

public record SetCommand(CleaningState cleaning) implements Command {

}
