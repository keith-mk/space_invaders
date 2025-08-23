import arcade
from .settings import WIDTH, HEIGHT, TITLE, PLAYER_SPEED

class Game(arcade.Window):
    def __init__(self):
        super().__init__(WIDTH, HEIGHT, TITLE, update_rate=1/60)
        arcade.set_background_color(arcade.color.BLACK)

        # Sprite + SpriteList (Arcade 3.x style)
        self.player = arcade.SpriteSolidColor(40, 20, arcade.color.WHITE)
        self.player.center_x = WIDTH // 2
        self.player.center_y = 40

        self.sprites = arcade.SpriteList()
        self.sprites.append(self.player)

        self.left = False
        self.right = False

    def on_draw(self):
        self.clear()
        self.sprites.draw()  # draw the list, not the sprite
        arcade.draw_text(
            "Arrows to move. Space does nothing… yet.",
            10, HEIGHT - 24, arcade.color.GRAY, 12
        )

    def on_key_press(self, symbol, modifiers):
        if symbol in (arcade.key.LEFT, arcade.key.A):
            self.left = True
        elif symbol in (arcade.key.RIGHT, arcade.key.D):
            self.right = True

    def on_key_release(self, symbol, modifiers):
        if symbol in (arcade.key.LEFT, arcade.key.A):
            self.left = False
        elif symbol in (arcade.key.RIGHT, arcade.key.D):
            self.right = False

    def on_update(self, dt):
        dx = (-PLAYER_SPEED if self.left else 0) + (PLAYER_SPEED if self.right else 0)
        self.player.center_x = max(
            self.player.width / 2,
            min(self.player.center_x + dx, WIDTH - self.player.width / 2),
        )

if __name__ == "__main__":
    Game()
    arcade.run()
