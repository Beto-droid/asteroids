# this allows us to use code from
# the open-source pygame library
# throughout this file
import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import *
from player import Player
from logger import log_state, log_event
from shot import Shot


def main():
    pygame.init()
    clock_time = pygame.time.Clock()
    delta_time = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    AsteroidField.containers = updatable
    AsteroidField()
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill(color=(0,0,0))
        for sprite in drawable:
            sprite.draw(screen)
        pygame.display.flip()
        updatable.update(delta_time)
        for aste in asteroids:
            for single_shot in shots:
                if aste.check_collisions(single_shot):
                    log_event("asteroid_shot")
                    aste.split()
            if aste.check_collisions(player):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()
        delta_time = clock_time.tick(60) / 1000


if __name__ == "__main__":
    main()
