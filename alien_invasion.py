import sys
import pygame

from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
from game_stats import GameStats
from time import sleep
class AlienInvasion:


    def __init__(self):
        "initializes game and creates game resources"

        pygame.init()
        self.clock = pygame.time.Clock()

        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")

        self.stats = GameStats(self)

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()
        self.aliens = pygame.sprite.Group()


        self._create_fleet()

        "Backround Color"
        self.bg_color = (230, 230, 230)

        self.game_active = True
        

    
    def run_game(self):
        "Start the main game loop"

        while True:
            self._check_events()

            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()


            self._update_screen()
            self.clock.tick(120)
            
            
    
    def _check_events(self):
        "respond to keypresses and mouse events"
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    self._check_keydown_events(event)
                    
                elif event.type == pygame.KEYUP:
                    self._check_keyup_events(event)
        
    def _check_keydown_events(self, event):
        "respond to keypresses"
        if event.key == pygame.K_DOWN:
            self.ship.moving_down = True
        elif event.key == pygame.K_UP:
            self.ship.moving_up = True
        elif event.key == pygame.K_q:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()

    def _check_keyup_events(self, event):
        if event.key == pygame.K_DOWN:
            self.ship.moving_down = False
        elif event.key == pygame.K_UP:
            self.ship.moving_up = False
    
    def _fire_bullet(self):
        "create a new bullet and add it to the bullets group"
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)



    def _update_bullets(self):
        #update bullets position
        self.bullets.update()

        #uses a copy of the bullet group or list because
        #length of the original changes. i think
        for bullet in self.bullets.copy():
                if bullet.rect.left >= self.screen.get_rect().right:
                    self.bullets.remove(bullet)

        #bullets remove aliens
        self._check_bullet_alien_collisions()
        

        

    def _check_bullet_alien_collisions(self):
        collisions = pygame.sprite.groupcollide(
            self.bullets,self.aliens, False, True)
        
        if not self.aliens:
            #destroy existing bullets and create new fleet
            self.bullets.empty()
            self._create_fleet()
    
    def _ship_hit(self):
        #respond to ship being hit

        if self.stats.ship_left > 0:
            self.stats.ship_left -= 1

            self.bullets.empty()
            self.aliens.empty()

            self._create_fleet()
            self.ship.center_ship()

            #pause briefly
            sleep(0.5)
        else:
            self.game_active = False
    
    def _update_aliens(self):
        "update the position of all aliens"
        self._check_fleet_edges()
        self.aliens.update()

        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        self._check_aliens_left()
 
    def _check_aliens_left(self):
        for alien in self.aliens.sprites():
            if alien.rect.left >= self.settings.screen_width:
                self._ship_hit()
                break

    def _check_fleet_edges(self):
        "respond if aliens reach the edge"
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        "drop the entire fleet and change direction"
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed
        self.settings.fleet_direction *= -1

    def _create_fleet(self):
        "create a fleet of aliens"
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size
        
        x_spacing = alien_width * 2
        y_spacing = alien_height

        num_rows = self.settings.screen_width // x_spacing
        num_columns = self.settings.screen_height / y_spacing

        for column in range(int((num_columns))):
            for row in range(int((num_rows))):
                x = self.settings.screen_width - (column + 1) *x_spacing
                y = alien_height + row * y_spacing
                self._create_alien(x,y)
                
        

    def _create_alien(self, x_position, y_position):
            "create an alien and place it in the row"
            new_alien = Alien(self)
            new_alien.x = x_position
            new_alien.rect.x = x_position
            new_alien.rect.y = y_position
            self.aliens.add(new_alien)

    def _update_screen(self):
        "update images on the screen and flip to the new screen"
        self.screen.fill(self.bg_color)    
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()
        self.aliens.draw(self.screen)
        pygame.display.flip()

if __name__ == "__main__":
    "make a game instance and run the game"

    ai = AlienInvasion()
    ai.run_game()

