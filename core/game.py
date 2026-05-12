import pygame

from core.settings import Settings
from core.game_state import GameState


class Game:
    """Main game class responsible for starting and running the game loop."""

    def __init__(self):
        pygame.init()

        self.settings = Settings()
        self.state = GameState()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption(self.settings.caption)

        self.clock = pygame.time.Clock()

    def run(self):
        """Run the main game loop."""
        while self.state.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(self.settings.fps)

        pygame.quit()

    def handle_events(self):
        """Handle pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.state.stop()

    def update(self):
        """Update game objects. Empty for Milestone 1."""
        pass

    def render(self):
        """Draw the current frame."""
        self.screen.fill(self.settings.bg_color)
        pygame.display.flip()
