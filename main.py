import pygame

pygame.init()
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
screen.fill((200, 0, 0))
pygame.display.flip()
pygame.time.wait(10000)
