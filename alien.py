import pygame
from pygame.sprite import Sprite


class Alien(Sprite):
    "a class to represent a single alien in the fleet."

    def __init__(self, ai_game):
        "initialize alien and set its starting position"
        #subclass of Sprite
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        #load the alien image and set its rect attribute
        self.image = pygame.image.load('images/alien.bmp')
        self.rect = self.image.get_rect()


        #start each new alien near the top left of the screen

        self.rect.topright = self.screen.get_rect().topright
        self.rect.y= self.rect.height

        #store the alien's exact horizontal position
        self.y = float(self.rect.y)


    def check_edges(self):
        "return true if alien is at edge of screen"
        screen_rect = self.screen.get_rect()
        return (self.rect.bottom >= screen_rect.bottom) or (self.rect.top <= screen_rect.top)
    
    

    def update(self):
        "move the alien to the right"
        self.y += self.settings.aliens_speed * self.settings.fleet_direction
        self.rect.y =  self.y