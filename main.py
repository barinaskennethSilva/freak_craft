import pygame
import traceback
import os
pygame.init()
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
clock = pygame.time.Clock()
font = pygame.font.Font(None, 32)

image = None
error = ""
try:
  BASE_DIR = os.path.dirname(os.path.abspath(__file__))
  path = os.path.join(BASE_DIR, "img", "tree_01.png")
  image = pygame.image.load(path).convert_alpha()
  image = pygame.transform.scale(image, screen.get_size())
except Exception:
  error = traceback.format_exc()

run = True
while run:
  clock.tick(30)
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      run = False

  screen.fill((200, 0, 0))  # red means the image did not load
  if image:
    screen.blit(image, (0, 0))
  else:
    lines = [l[i:i+45] for l in error.splitlines() for i in range(0, len(l), 45)]
    for n, line in enumerate(lines[-20:]):
      screen.blit(font.render(line, True, (255,255,255)), (10, 60 + n*30))
  pygame.display.update()

pygame.quit()
