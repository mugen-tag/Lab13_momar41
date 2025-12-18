
class Settings:
    "A class to store all settings for Alien Invasion"

    def __init__(self):
        "initializes game settings"

        # screen settings
        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230, 230, 230)
        
        #bullet settings
        self.bullet_speed = 5.0
        self.bullet_width = 30
        self.bullet_height = 6
        self.bullet_color = (60, 60, 60)
        self.bullets_allowed = 5
        
        #alien settings
        self.aliens_speed = 1
        self.fleet_drop_speed = 3
        #fleet direction 1 represents right and -1 left
        self.fleet_direction = 1

        #ship settings
        self.ship_speed = 5
        self.ship_limit = 3