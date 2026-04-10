import pygame
import time
import math
import threading

class GameObject:
    pygame.init()
    SCREEN_WIDTH = 1200
    SCREEN_HEIGHT = 600
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Mini Militia")
    clock = pygame.time.Clock()
    FPS = 120

    @classmethod
    def end(cls):
        pygame.quit()