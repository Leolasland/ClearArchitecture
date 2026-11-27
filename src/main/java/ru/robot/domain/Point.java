package ru.robot.domain;

/**
 * Обертка над @Point для неизменяемости
 */
public record Point(int x, int y) {

    public Point moveBy(int dx, int dy) {
        return new Point(x + dx, y + dy);
    }
}
