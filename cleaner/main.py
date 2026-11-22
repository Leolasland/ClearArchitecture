from robot_api import Robot

bot = Robot()
bot.start().move(10).turn(90).move(5).set_state("soap").stop()

# Или:
bot2 = Robot()
bot2.run(["set brush", "start", "move 3", "turn -45", "stop"])