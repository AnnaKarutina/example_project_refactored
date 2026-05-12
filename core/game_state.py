class GameState:
    """Stores the current state of the game."""

    def __init__(self):
        self.running = True

    def stop(self):
        self.running = False
