import random
import pygame,math
import sys

pygame.init()
clock = pygame.time.Clock()
real_screen = pygame.display.set_mode((0,0),pygame.FULLSCREEN)

black = (0,0,0)
fps = 60
#resources.
tile_size = 60
tile_img = {
  5: pygame.transform.scale(pygame.image.load("img/tree_02.png").convert_alpha(),(tile_size,tile_size)),
  4: pygame.transform.scale(pygame.image.load("img/tree_01.png").convert_alpha(),(tile_size,tile_size)),
  3: pygame.transform.scale(pygame.image.load("img/land_01.jpg").convert_alpha(),(tile_size,tile_size)),
}
tile_map = [
  [5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5],  [5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5],[3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],  [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],  [5,5,5,5,5,3,3,3,5,5,5,5,5,5,5,5,5,5,3,3,3,5,5,5],  [5,5,5,5,5,3,3,3,5,5,5,5,5,5,5,5,5,5,3,3,3,5,5,5],  [5,5,5,5,5,3,3,3,5,5,5,5,5,5,5,5,5,5,3,3,3,5,5,5],  [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],  [5,5,5,5,5,3,3,3,5,5,5,5,5,5,5,5,5,5,3,3,3,5,5,5],  [5,5,5,5,5,3,3,3,5,5,5,5,5,5,5,5,5,5,3,3,3,5,5,5],  [5,5,5,5,5,3,3,3,5,5,5,5,5,5,5,5,5,5,3,3,3,5,5,5],  [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],  [5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5],
  ]
  
def draw_map():
  for r, row in enumerate(tile_map):
    for c, tile in enumerate(row):
      if tile in tile_img:
        real_screen.blit(tile_img[tile], (c * tile_size, r * tile_size))
run = True
while run:
  dt = clock.tick(fps) / 1000

  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      run = False

  real_screen.fill(black)
  draw_map()
  pygame.display.update()

pygame.quit()
