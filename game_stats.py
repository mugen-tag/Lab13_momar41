class GameStats:
    "track stats"


    def __init__(self,ai_game):
        self.settings = ai_game.settings
        self.reset_stats()

    def reset_stats(self):
        "reset stats that change"
        self.ship_left = self.settings.ship_limit