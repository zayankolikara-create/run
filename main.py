
import arcade
import random

WIDTH = 600
HEIGHT = 700
TITLE = "Car Racing Game"

class RacingGame(arcade.Window):
    def __init__(self):
        super().__init__(WIDTH, HEIGHT, TITLE)
        self.car_x = 300
        self.car_y = 100
        self.enemies = []
        self.score = 0
        self.game_over = False

    def setup(self):
        self.enemies = []
        self.score = 0
        self.game_over = False
        self.car_x = 300

    def on_draw(self):
        self.clear()
        arcade.set_background_color(arcade.color.DARK_GREEN)

        # Road
        arcade.draw_rect_filled(
            arcade.XYWH(300, 350, 300, 700),
            arcade.color.DARK_GRAY
        )

        # Road lines
        for y in range(0, 700, 100):
            arcade.draw_rect_filled(
                arcade.XYWH(300, y, 10, 50),
                arcade.color.WHITE
            )

        # Player car
        arcade.draw_rect_filled(
            arcade.XYWH(self.car_x, self.car_y, 40, 70),
            arcade.color.BLUE
        )

        # Enemy cars
        for enemy in self.enemies:
            arcade.draw_rect_filled(
                arcade.XYWH(enemy[0], enemy[1], 40, 70),
                arcade.color.RED
            )

        arcade.draw_text(
            f"Score: {self.score}",
            20, 650, arcade.color.WHITE, 20
        )

        if self.game_over:
            arcade.draw_text(
                "GAME OVER!",
                170, 350, arcade.color.YELLOW, 35
            )
            arcade.draw_text(
                "Press ENTER to restart",
                170, 300, arcade.color.WHITE, 18
            )

    def on_update(self, delta_time):
        if self.game_over:
            return

        if random.randint(1, 35) == 1:
            self.enemies.append([
                random.choice([200, 300, 400]),
                750
            ])

        for enemy in self.enemies:
            enemy[1] -= 5

            if (abs(enemy[0] - self.car_x) < 35 and
                abs(enemy[1] - self.car_y) < 60):
                self.game_over = True

            if enemy[1] < 0:
                self.score += 1

        self.enemies = [
            enemy for enemy in self.enemies
            if enemy[1] > -50
        ]

    def on_key_press(self, key, modifiers):
        if key == arcade.key.LEFT and self.car_x > 180:
            self.car_x -= 100

        if key == arcade.key.RIGHT and self.car_x < 420:
            self.car_x += 100

        if key == arcade.key.ENTER and self.game_over:
            self.setup()

game = RacingGame()
game.setup()
arcade.run()

