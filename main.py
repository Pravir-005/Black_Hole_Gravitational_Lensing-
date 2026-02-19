import pygame
import numpy as np
import random
import math
import sys


pygame.init()

Width=500
Height=500

screen = pygame.display.set_mode((Width,Height))
pygame.display.set_caption("Black Hole Gravitational Lensing")

clock=pygame.time.Clock()

CENTER = np.array([Width // 2, Height // 2])
BH_RADIUS = 50
DISK_INNER = 70
DISK_OUTER = 140
LENS_STRENGTH = 20000
Num_Stars=600
stars=np.array([
    [random.randint(0,Width),random.randint(0,Height)]
    for _ in range(Num_Stars)
])

def draw_acceleration_disk(angle_offset):
    for r in range(DISK_INNER,DISK_OUTER):
        angle=(r*0.05+angle_offset)
        x=CENTER[0]+r*math.cos(angle)
        y=CENTER[1]+r*math.sin(angle)

        intensity=255-int((r-DISK_INNER)/(DISK_OUTER-DISK_INNER)*200)
        color=(255,intensity,50)

        pygame.draw.circle(screen,color,(int(x),int(y)),2)

def draw_einstein_ring():
    ring_radius=DISK_OUTER+20
    pygame.draw.circle(screen, (200, 200, 255), CENTER, ring_radius, 2)

def gravitational_lens(star):
    dx = star[0] - CENTER[0]
    dy = star[1] - CENTER[1]
    r = math.sqrt(dx**2 + dy**2)

    if r < BH_RADIUS:
        return None
    distortion = LENS_STRENGTH / (r + 0.1)
    new_x = star[0] + distortion * (dx / r)
    new_y = star[1] + distortion * (dy / r)

    return int(new_x), int(new_y)

def draw_event_horizon():
    for i in range(10):
        alpha = 100 - i * 10
        radius = BH_RADIUS + i
        glow_surface = pygame.Surface((Width, Height), pygame.SRCALPHA)
        pygame.draw.circle(glow_surface, (100, 0, 150, alpha), CENTER, radius)
        screen.blit(glow_surface, (0, 0))

    pygame.draw.circle(screen, (0, 0, 0), CENTER, BH_RADIUS)

angle_offset = 0
running = True

while running:
    clock.tick(60)
    screen.fill((0, 0, 10))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for star in stars:
        new_pos = gravitational_lens(star)
        if new_pos:
            pygame.draw.circle(screen, (255, 255, 255), new_pos, 2)

    draw_einstein_ring()
    draw_acceleration_disk(angle_offset)
    draw_event_horizon()

    angle_offset += 0.03  # rotation speed

    pygame.display.flip()
    
pygame.quit()
sys.exit()