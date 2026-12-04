import pygame
import random
pygame.init()

sprite_color_change_event = pygame.USEREVENT +1
bg_color_change_event = pygame.USEREVENT +2

BLUE = pygame.Color('blue')
DARKBLUE = pygame.Color('darkblue')
LIGHTBLUE = pygame.Color('lightblue')
YELLOW = pygame.Color('yellow')
MAGENTA = pygame.Color('magenta')
WHITE = pygame.Color("white")
ORANGE = pygame.Color('orange')

class Sprite(pygame.sprite.Sprite):
    def __init__(self,color,height,width):
        super().__init__()
        self.image = pygame.Surface((width,height))
        self.image.fill(color)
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
    def color_change(self):
        self.image.fill(random.choice([YELLOW, MAGENTA, WHITE, ORANGE]))
def change_bg_color():
    global bg_color
    bg_color = random.choice([BLUE, LIGHTBLUE, DARKBLUE])
all_sprites_list = pygame.sprite.Group()
sp1 = Sprite(WHITE, 30, 35)
sp1.rect.x = random.randint(0,470)
sp1.rect.y = random.randint(0,365)
all_sprites_list.add(sp1)

screen = pygame.display.set_mode((500,400))
pygame.display.set_caption("Boundary Sprite")
bg_color = BLUE
screen.fill(bg_color)

exit = False
clock = pygame.time.Clock()
while not exit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True
        elif event.type == sprite_color_change_event:
            sp1.color_change()
        elif event.type == bg_color_change_event:
            change_bg_color()
    all_sprites_list.update()
    screen.fill(bg_color)
    all_sprites_list.draw(screen)
    pygame.display.flip()
    clock.tick(240)
pygame.quit()