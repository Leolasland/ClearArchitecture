package ru.robot.command;

public sealed interface Command permits MoveCommand, TurnCommand, SetCommand, StartCommand, StopCommand {

}
