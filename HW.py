import pygame
import random
pygame.init()

sprite_color_change_event = pygame.USEREVENT +1
bg_color_change_event = pygame.USEREVENT +2

RED = pygame.Color('red')
YELLOW = pygame.Color('yellow')
ORANGE = pygame.Color('orange')
GREEN = pygame.Color('green')

screen = pygame.display.set_mode((500,400))
pygame.display.set_caption("Boundary Sprite")
bg_color = RED
screen.fill(bg_color)

class Sprite(pygame.sprite.Sprite):
    def __init__(self,image,color,height,width):
        super().__init__()
        self.image = pygame.transform.scale(image, (50,50))
        self.rect = self.image.get_rect()
        self.velocity = [random.choice([-1,1]), random.choice([-1,1])]
    def update(self):
        self.rect.move_ip(self.velocity)
        boundary_hit = False
        if self.rect.left <= 0 or self.rect.right >= 500:
            self.velocity[0] = -self.velocity[0]
            boundary_hit = True
        if self.rect.top <= 0 or self.rect.bottom >= 400:
            self.velocity[1] = -self.velocity[1]
            boundary_hit = True
        if boundary_hit:
            pygame.event.post(pygame.event.Event(sprite_color_change_event))
            pygame.event.post(pygame.event.Event(bg_color_change_event))

def change_bg_color():
    global bg_color
    bg_color = random.choice([RED, YELLOW, ORANGE, GREEN])
all_sprites_list = pygame.sprite.Group()
sp1 = Sprite(pygame.image.load('car.jpg'), False, 50, 50)
sp1.rect.x = random.randint(0,470)
sp1.rect.y = random.randint(0,365)
all_sprites_list.add(sp1)

exit = False
clock = pygame.time.Clock()
while not exit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True
        elif event.type == bg_color_change_event:
            change_bg_color()
            if bg_color == RED:
                pygame.display.set_caption("STOP")
            elif bg_color == YELLOW:
                pygame.display.set_caption("WAIT")
            elif bg_color == GREEN:
                pygame.display.set_caption("GO")
            else:
                pygame.display.set_caption("Be careful!")
    all_sprites_list.update()
    screen.fill(bg_color)
    all_sprites_list.draw(screen)
    pygame.display.flip()
    clock.tick(240)
pygame.quit()