import pygame

class Ship:
    "a class to manage the ship"

    def __init__(self, ai_game):
        "initialize the ship and set its starting position"

        self.screen = ai_game.screen
        self.settings = ai_game.settings
        self.screen_rect = ai_game.screen.get_rect()


        #load the ship image and get its rect.

        self.image = pygame.transform.rotate(pygame.image.load('images/ship.bmp'),-90)
        self.rect = self.image.get_rect()

        #start each new ship at the bottom center of the screen.
        self.rect.left = self.screen_rect.left
        self.rect.centery = self.screen_rect.centery

        self.y = float(self.rect.y)

        self.moving_up = False
        self.moving_down = False

    def update(self):
        "update the ships position based on the movement flag"
        if self.moving_down and self.rect.bottom < self.screen_rect.bottom:
            self.y += self.settings.ship_speed
        if self.moving_up and self.rect.top > 0:
            self.y -= self.settings.ship_speed

        # update rect object from self.x
        self.rect.y = self.y

    
    def blitme(self):
        "draw the ship at its current location"
        
        self.screen.blit(self.image, self.rect)

    def center_ship(self):
        self.rect.midleft = self.screen_rect.midleft
        self.y = float(self.rect.y)