import sys, traceback
import pygame
import game
def show_error(kind, value, tb):
  msg = "".join(traceback.format_exception(kind, value, tb))
  print(msg)
  pygame.init()
  screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
  font = pygame.font.Font(None, 32)
  lines = [l[i:i+45] for l in msg.splitlines() for i in range(0, len(l), 45)]
  while True:
    pygame.event.pump()
    screen.fill((200,0,0))
    for n, line in enumerate(lines[-20:]):
      screen.blit(font.render(line, True, (255,255,255)), (10, 60 + n*30))
    pygame.display.update()
    pygame.time.wait(100)

sys.excepthook = show_error  # runs when any Python error is not caught