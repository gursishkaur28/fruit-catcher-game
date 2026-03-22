import pygame
import random
import sys
import os

pygame.init()

WIDTH = 600
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Fruit Catcher PRO")

base_path = os.path.dirname(__file__)

# BACKGROUND
background = pygame.image.load(os.path.join(base_path,"backgroung.png"))
background = pygame.transform.scale(background,(WIDTH,HEIGHT))

# LOAD IMAGES
apple = pygame.image.load(os.path.join(base_path,"apple.png"))
banana = pygame.image.load(os.path.join(base_path,"banana.png"))
orange = pygame.image.load(os.path.join(base_path,"orange.png"))
kiwi = pygame.image.load(os.path.join(base_path,"kiwi.png"))
watermelon = pygame.image.load(os.path.join(base_path,"watermelon.png"))
bomb = pygame.image.load(os.path.join(base_path,"bomb.png"))
basket = pygame.image.load(os.path.join(base_path,"basket.png"))

# SCALE
apple = pygame.transform.scale(apple,(70,70))
banana = pygame.transform.scale(banana,(70,70))
orange = pygame.transform.scale(orange,(70,70))
kiwi = pygame.transform.scale(kiwi,(70,70))
watermelon = pygame.transform.scale(watermelon,(70,70))
bomb = pygame.transform.scale(bomb,(70,70))
basket = pygame.transform.scale(basket,(200,90))

catch_sound = pygame.mixer.Sound(os.path.join(base_path,"catch.wav"))

fruits = [apple, banana, orange, kiwi, watermelon]

font = pygame.font.SysFont(None,40)
big_font = pygame.font.SysFont(None,70)

clock = pygame.time.Clock()

# EXPLOSION EFFECT
def explosion(x,y):

    for r in range(10,140,10):

        screen.blit(background,(0,0))

        pygame.draw.circle(screen,(255,0,0),(x,y),r)
        pygame.draw.circle(screen,(255,120,0),(x,y),r-10)
        pygame.draw.circle(screen,(255,255,0),(x,y),r-20)

        pygame.display.update()
        pygame.time.delay(30)

# RESET GAME
def reset():

    global basket_x,basket_y,obj,obj_x,obj_y,score,angle,game_over

    basket_x = WIDTH//2
    basket_y = HEIGHT-80

    obj = random.choice(fruits + [bomb])
    obj_x = random.randint(0,WIDTH-50)
    obj_y = -50

    angle = 0
    score = 0
    game_over = False

reset()

basket_speed = 10

running = True

while running:

    screen.blit(background,(0,0))

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if game_over:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    reset()

    if not game_over:

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            basket_x -= basket_speed

        if keys[pygame.K_RIGHT]:
            basket_x += basket_speed

        # SMOOTH SPEED INCREASE
        speed = 5 + score*0.15

        obj_y += speed

        # ROTATING FRUITS
        angle += 3
        rotated = pygame.transform.rotate(obj,angle)

        screen.blit(rotated,(obj_x,obj_y))
        screen.blit(basket,(basket_x,basket_y))

        # CATCH CHECK
        if obj_y > basket_y-40 and obj_x > basket_x-40 and obj_x < basket_x+80:

            if obj == bomb:

                explosion(obj_x+25,obj_y+25)
                game_over = True

            else:

                catch_sound.play()
                score += 1

            obj = random.choice(fruits + [bomb])
            obj_x = random.randint(0,WIDTH-50)
            obj_y = -50
            angle = 0

        # MISSED FRUIT
        if obj_y > HEIGHT:

            if obj != bomb:
                game_over = True
            else:
                obj = random.choice(fruits + [bomb])
                obj_x = random.randint(0,WIDTH-50)
                obj_y = -50
                angle = 0

    else:

        over = big_font.render("GAME OVER",True,(255,50,50))
        restart = font.render("Press R to Restart",True,(255,255,255))

        screen.blit(over,(WIDTH//2-180,HEIGHT//2-60))
        screen.blit(restart,(WIDTH//2-140,HEIGHT//2+10))

    score_text = font.render("Score: "+str(score),True,(255,255,255))
    screen.blit(score_text,(10,10))

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()