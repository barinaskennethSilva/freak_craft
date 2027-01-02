import random
import pygame,math
import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
pygame.init()
clock = pygame.time.Clock()
real_screen = pygame.display.set_mode((0,0),pygame.FULLSCREEN)
real_width,real_height = real_screen.get_size()

black = (0,0,0)
fps = 60
#resources.
#map
tree_01 = os.path.join(BASE_DIR, "img", "tree_02.png")
land_01 = os.path.join(BASE_DIR,"img","land_01.png")
tile_size = 60
tile_img = {
  5: pygame.transform.scale(pygame.image.load(tree_01).convert_alpha(),(tile_size,tile_size)),
  4: pygame.transform.scale(pygame.image.load(tree_01).convert_alpha(),(tile_size,tile_size)),
  3: pygame.transform.scale(pygame.image.load(land_01).convert_alpha(),(tile_size,tile_size)),
}
tile_map = [
  [5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5],  [5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5],[3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],  [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],  [5,5,5,5,5,3,3,3,5,5,5,5,5,5,5,5,5,5,3,3,3,5,5,5],  [5,5,5,5,5,3,3,3,5,5,5,5,5,5,5,5,5,5,3,3,3,5,5,5],  [5,5,5,5,5,3,3,3,5,5,5,5,5,5,5,5,5,5,3,3,3,5,5,5],  [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],  [5,5,5,5,5,3,3,3,5,5,5,5,5,5,5,5,5,5,3,3,3,5,5,5],  [5,5,5,5,5,3,3,3,5,5,5,5,5,5,5,5,5,5,3,3,3,5,5,5],  [5,5,5,5,5,3,3,3,5,5,5,5,5,5,5,5,5,5,3,3,3,5,5,5],  [3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],  [5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5,5],
  ]
  
  #camera dimensions
map_width = len(tile_map[0]) * tile_size
map_height = len(tile_map) * tile_size
# 2. Dynamic camera view that matches your phone's screen ratio (2.0 = 2x zoom)
zoom = 2.0
def get_camera_surface(r_w, r_h):
  # Ensure camera is never larger than the map itself
  c_w = min(int(r_w / zoom), map_width)
  c_h = min(int(r_h / zoom), map_height)
  return c_w, c_h, pygame.Surface((c_w,c_h))
cam_w, cam_h, cam_surface = get_camera_surface(real_width,real_height)
#smaller camera views(zoom)
camera_offset = pygame.Vector2(0,0)
S_width = len(tile_map[0]) * tile_size
S_height = len(tile_map) * tile_size
cam_w = S_width // 2
cam_h = S_height // 2
screen = pygame.Surface((cam_w,cam_h))
# 2. Calculate uniform scale to prevent stretching on tall/wide screens
scale = min(real_width / S_width, real_height / S_height)
new_width = int(S_width * scale)
new_height = int(S_height * scale)

# Center the scaled surface on the device screen
offset_x = (real_width - new_width) // 2
offset_y = (real_height - new_height) // 2
def calculate_scale(r_w, r_h):
  # Use max() so the game fills 100% of the screen without black bars or stretching
  scale = max(r_w / S_width, r_h / S_height)
  new_w = int(S_width * scale)
  new_h = int(S_height * scale)
  off_x = (r_w - new_w) // 2
  off_y = (r_h - new_h) // 2
  return new_w, new_h, off_x, off_y


new_width, new_height, offset_x, offset_y = calculate_scale(
    real_width, real_height
)
def tile_draw(cam_x,cam_y):
  for r, row in enumerate(tile_map):
    for c, tile in enumerate(row):
      if tile != 0:
  #subtract camera offset do tile scroll opposite to player movrment
        draw_x = (c * tile_size) - cam_x
        draw_y = (r * tile_size) - cam_y
# Only draw tiles visible inside the camera view (improves mobile FPS)  
      if -tile_size < draw_x < cam_w and -tile_size < draw_y < cam_h:
        screen.blit(tile_img[tile],(draw_x,draw_y))
  # --- DRAW ANIMALS ---
  for a in animals:
    frames = ram_dirs[a["facing"]]
    a_img = frames[a["anim_index"]]
 #   a_img = ram_right[0] if a["facing"] == "right" else ram_left[0]
    a_screen_pos = (a["pos"].x - cam_x, a["pos"].y - cam_y)
    screen.blit(a_img, a_img.get_rect(center=a_screen_pos))
        
#player        
def scale(img,s):
  return pygame.transform.smoothscale(img,(int(img.get_width()*s),int(img.get_height()*s)))
player_scale = 0.3
player_pos = pygame.Vector2(50, 150)
player_speed = 220
#player
hero_left01 = [os.path.join(BASE_DIR, "img", f"hero_left0{i}.png") for i in range(1,5)]
hero_right01 = [os.path.join(BASE_DIR,"img", f"hero_right0{i}.png") for i in range(1,5)]
hero_up01 = [os.path.join(BASE_DIR,"img", f"hero_up0{i}.png") for i in range(1,5)]
hero_down01 = [os.path.join(BASE_DIR,"img",f"hero_down0{i}.png") for i in range(1,5)]
walk_left = [scale(pygame.image.load(p).convert_alpha(),player_scale) for p in hero_left01]
walk_right = [scale(pygame.image.load(p).convert_alpha(),player_scale) for p in hero_right01]
walk_up = [scale(pygame.image.load(p).convert_alpha(),player_scale) for p in hero_up01]
walk_down = [scale(pygame.image.load(p).convert_alpha(),player_scale) for p in hero_down01]

idle = {
  "down":walk_down[0],
  "up":walk_up[0],
  "right":walk_right[0],
  "left":walk_left[0]
}
current_sprite = idle["right"]
facing = "right"
anim_index = 0
anim_timer = 0
anim_speed = 0.15
#targeting
WHITE = (255,255,255)
def draw_targeting_cursor(surface,p_pos,p_facing,c_x,c_y):
  # offset 75 pixels in the direction the player is facing
  offsets = {
    "right":(75, 0),
    "left":(-75, 0),
    "up":(0, -75),
    "down":(0, 75),
  }
  dx,dy = offsets[p_facing]
  #convert worod cordinates to camera screen cordinates
  x = int(p_pos.x - c_x + dx)
  y = int(p_pos.y - c_y + dy)
  color = (230,65,65)
  #circle
  pygame.draw.circle(surface,color,(x,y),7,1)
  #crosshair lines
  pygame.draw.line(surface,color,(x - 12,y),(x - 4, y), 1)
  pygame.draw.line(surface,color,(x + 4,y),(x + 12, y), 1)
  pygame.draw.line(surface,color,(x, y - 12),(x, y - 4),1)
  pygame.draw.line(
        surface, color,
        (x, y + 4), (x, y + 12), 1
    )

    # Center dot
  pygame.draw.rect(
        surface, WHITE,
        (x - 1, y - 1, 2, 2)
    )
#animal
ram_right01 = [os.path.join(BASE_DIR,"img",f"ram_right0{i}.png") for i in range(1,3)]
ram_left01 = [os.path.join(BASE_DIR,"img",f"ram_left0{i}.png") for i in range(1,3)]
ram_up01 = [os.path.join(BASE_DIR,"img",f"ram_up0{i}.png") for i in range(1,3)]
ram_down01 = [os.path.join(BASE_DIR,"img",f"ram_down0{i}.png") for i in range(1,3)]
ram_scale = 2
ram_right = [ scale(pygame.image.load(p).convert_alpha(),ram_scale) for p in ram_right01]
ram_up = [ scale(pygame.image.load(p).convert_alpha(),ram_scale) for p in ram_up01]
ram_left = [pygame.transform.flip(img, True, False) for img in ram_right]
ram_down = [ scale(pygame.image.load(p).convert_alpha(),ram_scale) for p in ram_down01]
ram_dirs = {
  "right":ram_right,
  "left":ram_left,
  "up":ram_up,
  "down":ram_down
}
#spwan girl
girl_right01 = [os.path.join(BASE_DIR,"img",f"girl_right0{i}.png") for i in range(1,5)]
extra_scale = 0.3
girl_pos = pygame.Vector2(1270,620)
girl_right = [scale(pygame.image.load(p).convert_alpha(),extra_scale) for p in girl_right01]
extra_frame = 0.0
extra_anim_speed = 0.12
#Spawn boys
boy_left01 = [os.path.join(f"img/boy_left0{i}.png") for i in range(1,5)]
boy_pos = pygame.Vector2(1350,625)
boy_left = [scale(pygame.image.load(p).convert_alpha(),extra_scale) for p in boy_left01]
#display message
my_font = pygame.font.Font(None, 64)
my_text = my_font.render("Happy New year! Wala kanin Bosing!",True, (255,223,0))
my_shadow = my_font.render("Happy New year! Wala kanin Bosing!",True,(0, 0, 0))
# Spawn 4 sheep at open grass positions on your map
animals = []
spawn_points = [(350,150),(600,150),(350,450),(1100, 690)]
for sx, sy in spawn_points:
  animals.append({
  "pos":pygame.Vector2(sx,sy),
  "dir":pygame.Vector2(0,0),
  "timer":random.uniform(1.0,3.0),
  "speed":65,
  "facing":"right",
  "anim_timer":0.0,
  "anim_index":0,
}) 

#joystick
joy_margin_x = 100
joy_margin_y = 100
joy_radius = 120
knob_radius = 60
joy_vector = pygame.Vector2()
joy_base = pygame.Vector2(joy_margin_x,new_height - joy_margin_y)
knob_pos = joy_base.copy()
joy_active = False
def get_joystick_pos(r_w,r_h):
  margin_from_left = 150
  margin_from_bottom = 150
  return pygame.Vector2(margin_from_left,r_h - margin_from_bottom)
joy_base = get_joystick_pos(real_width,real_height) 
knob_pos = joy_base.copy()

def firing_joystick(f_w,f_h):
  return pygame.Vector2(f_w -150,f_h - 150)
joy_firing = firing_joystick(real_width,real_height)  

#draw firing button
def draw_firing_button(surface,center_pos,radius):
  bx,by = int(center_pos.x),int(center_pos.y)
#outer button circle
  pygame.draw.circle(surface,(180, 40, 40),(bx,by),radius)
  pygame.draw.circle(surface,(255,255,255),(bx,by),radius,3)
#bullet icon
  b_width = int(radius * 0.35)
  b_height = int(radius * 0.65)
  tip_height = int(b_height * 0.35)
  body_height = b_height - tip_height
#bullet tip triangle
  tip_top = (bx,by - b_height // 2)
  tip_left = (bx - b_width // 2, by - b_height // 2 + tip_height)
  tip_right = (bx + b_width // 2, by - b_height // 2 + tip_height)
  pygame.draw.polygon(surface,(210,120,40),[tip_top,tip_left,tip_right])
  #bullet body rectangle
  body_rect = pygame.Rect(bx - b_width // 2,by - b_height // 2 + tip_height,b_width,body_height)
  pygame.draw.rect(surface,(245,190,50),body_rect)
#bullet settings
bullets = []
bullet_speed = 500
shoot_cooldown = 0.0
def fire_bullet(p_pos, p_facing):
  dirs = {
    "right":pygame.Vector2(1, 0),
    "left":pygame.Vector2(-1,0),
    "up":pygame.Vector2(0,-1),
    "down":pygame.Vector2(0,1),
  }
  bullets.append({"pos":p_pos.copy(), "dir": dirs[p_facing]})
def check_collision(pos,ignore_animal=None):
  #create a hitbox the players feet 
  hitbox = pygame.Rect(0,0,28,28)
  hitbox.center = pos
  # Check all 4 corners of the player's hitbox 
  corners = [
    hitbox.topleft,
    hitbox.topright,
    hitbox.bottomleft,
    hitbox.bottomright
    ]
  for cx, cy in corners:
    col = int(cx // tile_size)
    row = int(cy // tile_size)
#block movement outside the map bounderies    
    if row < 0 or row >= len(tile_map) or col >= len(tile_map[0]):
       return True
    # Trigger collision if the tile is a tree (4 or 5)
    if tile_map[row][col] in (4, 5):
        return True   
#check collision against animals   
    for a in animals:
      if a is ignore_animal:
        continue
      ram_hitbox = pygame.Rect(0, 0, 32, 28) #adjust size to hit ram
      ram_hitbox.center = a["pos"]
      if hitbox.colliderect(ram_hitbox):
        return True
  return False
  
run = True
while run:
# 1. Continuously check actual screen dimensions (fixes Android rotation bugs)
   dt = clock.tick(fps) / 1000
   if shoot_cooldown > 0:
     shoot_cooldown -= dt
   current_w,current_h = real_screen.get_size()
   if (current_w,current_h) != (real_width,real_height):
     real_width,real_height = current_w,current_h
     cam_w, cam_h, cam_surface = get_camera_surface(real_width,real_height)
     new_width,new_height,offset_x,offset_y = calculate_scale(real_width,real_height)
     joy_base = get_joystick_pos(real_width,real_height)
     joy_firing = firing_joystick(real_width,real_height)
     if not joy_active:
       knob_pos = joy_base.copy()
   for event in pygame.event.get():
     if event.type == pygame.QUIT:
        run = False
     if event.type == pygame.VIDEORESIZE:
        real_width, real_height = event.w, event.h
        new_width, new_height, offset_x, offset_y = calculate_scale(
          real_width, real_height
      )
     elif event.type == pygame.MOUSEBUTTONDOWN:
       if math.dist(event.pos,joy_base) <= joy_radius:
         joy_active = True
       elif (math.dist(event.pos,joy_firing) <= knob_radius and shoot_cooldown <= 0):
         fire_bullet(player_pos,facing)
         shoot_cooldown = 0.25
     elif event.type == pygame.FINGERDOWN:
         touch_pos = (event.x * real_width, event.y * real_height)
         if (math.dist(touch_pos,joy_firing) <= knob_radius and shoot_cooldown <= 0):
           fire_bullet(player_pos,facing)
           shoot_cooldown = 0.25
     elif event.type == pygame.MOUSEBUTTONUP:
       joy_active = False
       joy_vector.update(0,0)
       knob_pos = joy_base.copy()
     elif event.type == pygame.MOUSEMOTION and joy_active:
       d = pygame.Vector2(event.pos) - joy_base
       if d.length() > joy_radius:
         d.scale_to_length(joy_radius)
         knob_pos = joy_base + d
         joy_vector = d / joy_radius
   if  joy_vector.length() > 0:
#      anim_counter += 1
      move = joy_vector * player_speed * dt
      if not check_collision(player_pos + (move.x, 0)):
        player_pos.x += move.x
        anim_timer += dt
      if not check_collision(player_pos + (0, move.y)):
        player_pos.y += move.y
        anim_timer += dt
      if anim_timer >= anim_speed:
        anim_timer = 0
        anim_index = (anim_index + 1) % 4
      if abs(move.x) > abs(move.y):
        facing = "right" if move.x > 0 else "left"
      else:
        facing = "down" if move.y > 0 else "up"
      current_sprite = {
        "down":walk_down,
        "up":walk_up,
        "right":walk_right,
        "left":walk_left
      }[facing][anim_index]
   else:  
        current_sprite = idle[facing]
   extra_frame += extra_anim_speed     
   if extra_frame >= len(girl_right) and extra_frame >= len(boy_left):
     extra_frame = 0.0
     
# Center camera on player and clamp inside map edges  
   cam_x = max(0, min(player_pos.x - cam_w // 2, map_width - cam_w))
   cam_y = max(0,min(player_pos.y - cam_h // 2,map_height - cam_h))
   screen.fill(black)   
   tile_draw(cam_x,cam_y)	
# Draw player shifted by camera offset_x 
   player_screen_pos = (player_pos.x - cam_x,player_pos.y - cam_y)
   screen.blit(current_sprite,current_sprite.get_rect(center=player_screen_pos))
#draw bullets
   for b in bullets[:]:
     b["pos"] += b["dir"] * bullet_speed * dt
     #check which map tile bullet is on
     col = int(b["pos"].x // tile_size)
     row = int(b["pos"].y // tile_size)
     #remove bullet if hits the leaves the map or hits a tree (4 or 5)
     if (row < 0 or row >= len(tile_map) or col < 0 or col >= len(tile_map[0]) or tile_map[row][col] in (4, 5)):
       bullets.remove(b)
       continue
     #check if bullet hits a ram
     hit_ram = False
     for a in animals[:]:
       if b["pos"].distance_to(a["pos"]) < 24:
         animals.remove(a) #remove hit ram or subtract ram life
         hit_ram = True
         break
     if hit_ram:
       bullets.remove(b)
       continue
     #draw bullet shifted by camera offsets
     boy_screen_pos = (int(b["pos"].x - cam_x), int(b["pos"].y - cam_y))
     pygame.draw.circle(screen,(255,230,50),boy_screen_pos, 4)
#girl character
   girl_screen_pos = (girl_pos.x - cam_x,girl_pos.y - cam_y)
   screen.blit(girl_right[int(extra_frame)],girl_screen_pos) 
#boy character 
   boy_screen_pos = (boy_pos.x - cam_x,boy_pos.y - cam_y)
   screen.blit(boy_left[int(extra_frame)],boy_screen_pos)
   #targeting cursor  
   draw_targeting_cursor(screen,player_pos,facing,cam_x,cam_y)   
   real_screen.fill(black)
   scale_screen = pygame.transform.scale(screen,(new_width, new_height))
   real_screen.blit(scale_screen,(offset_x,offset_y))
# Check if your player is within 80 pixels of the girl/boy meetup spot
   if player_pos.distance_to(girl_pos) < 80:
    # Center the message near the top-middle of your phone screen
      text_rect = my_text.get_rect(center=(real_width // 2, real_height // 4))
    
    # Draw shadow first, then gold text on top so it's easy to read over trees/grass
      real_screen.blit(my_shadow, text_rect.move(4, 4))
      real_screen.blit(my_text, text_rect)

#animals movement
     # --- UPDATE ANIMALS (AI WANDERING) ---
   for a in animals:
    a["timer"] -= dt
    if a["timer"] <= 0:
      # Pick a new random behavior every 1.5 to 3.5 seconds
      a["timer"] = random.uniform(1.5, 3.5)
      if random.random() < 0.4:
        a["dir"] = pygame.Vector2(0, 0)  # Stand still and graze
      else:
        angle = random.uniform(0, math.tau)
        a["dir"] = pygame.Vector2(math.cos(angle), math.sin(angle))

    if a["dir"].length() > 0:
     a_move = a["dir"] * a["speed"] * dt
     a["anim_timer"] += dt
     if a["anim_timer"] >= 0.18:
       a["anim_timer"] = 0
       a["anim_index"] = (a["anim_index"] + 1) % len(ram_dirs[a["facing"]])
     else:
       # Reset to standing frame (01) when stopped
      a["anim_index"] = 0
      # Use your existing check_collision so sheep don't walk through trees!
      if not check_collision(a["pos"] + (a_move.x, 0),ignore_animal=a):
        a["pos"].x += a_move.x
      else:
        a["dir"].x *= -1  # Bounce off tree

      if not check_collision(a["pos"] + (0, a_move.y)):
        a["pos"].y += a_move.y
      else:
        a["dir"].y *= -1  # Bounce off tree
      if abs(a["dir"].x) > abs(a["dir"].y):
        a["facing"] = "right" if a["dir"].x > 0 else "left"
      else:
        a["facing"] = "down" if a["dir"].y > 0 else "up"
      a["anim_timer"] += dt
      if a["dir"].x >= 0.18:
         a["anim_timer"] = 0
         a["anim_timer"] = (a["anim_index"] + 1) % len(ram_dirs[a["facing"]])
      else:
          a["anim_index"] = 0



   #joystick for hero movement
   pygame.draw.circle(real_screen,(60,60,60),joy_base,joy_radius)
   pygame.draw.circle(real_screen,(160,160,160),knob_pos,knob_radius)
   #button for firing
  # pygame.draw.circle(real_screen,(200,60,60),joy_firing,knob_radius)
   draw_firing_button(real_screen,joy_firing,knob_radius)
   pygame.display.update()
pygame.quit()
