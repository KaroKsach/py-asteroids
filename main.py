import pygame
from constants import SCREEN_WIDTH,SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    pygame.init()
    game_clock = pygame.time.Clock()
    dt = 0
    hit_time = None

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)

    print(f'Starting Asteroids with pygame version: {pygame.version.ver}')
    print(f'Screen width: {SCREEN_WIDTH}')
    print(f'Screen height: {SCREEN_HEIGHT}')

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    while True:
        if player.is_invincible():
            if game_clock.get_time() - hit_time >= 120:
                player.toggle_invincibility()
                hit_time = None
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(player) and not(player.is_invincible()):
                log_event("player_hit")
                player.damage()
                player.toggle_invincibility()
                hit_time = game_clock.get_time()

                print(f"Lives: {player.get_lives()}")
                if player.get_lives() == 0:
                    print("Game over!")
                    sys.exit()
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    player.add_score(asteroid.get_score())
                    print(f"Score: {player.get_score()}")
                    shot.kill()


        screen.fill('black')

        for item in drawable:
            item.draw(screen)

        pygame.display.flip()
        dt = game_clock.tick(60)/1000






if __name__ == "__main__":
    main()
