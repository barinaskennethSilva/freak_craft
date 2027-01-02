import os
import pygame

pygame.init()
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
font = pygame.font.Font(None, 32)

try:
  names = sorted(os.listdir("img"))
  lines = ["total: %d" % len(names)]
  lines += [repr(n) for n in names if n.startswith(("tree", "land"))]
except Exception as e:
  lines = [str(e)[i:i+45] for i in range(0, len(str(e)), 45)]

run = True
while run:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      run = False
  screen.fill((200, 0, 0))
  for n, line in enumerate(lines):
    screen.blit(font.render(line, True, (255,255,255)), (10, 60 + n*30))
  pygame.display.update()
  pygame.time.wait(100)

pygame.quit()
