
import random
import pygame
pygame.mixer.init()
pygame.init()

screen = pygame.display.set_mode((750,750))
pygame.display.set_caption("Escape the Hunter")

font1 = pygame.font.SysFont(None,36)
font2 = pygame.font.SysFont(None,36)
font3 = pygame.font.SysFont(None,36)
font4 = pygame.font.SysFont(None,36)
font5 = pygame.font.SysFont(None,36)
font6 = pygame.font.SysFont(None,36)
font7 = pygame.font.SysFont(None,36)
font8 = pygame.font.SysFont(None,36)
font9 = pygame.font.SysFont(None,36)
font10 = pygame.font.SysFont(None,36)
font11 = pygame.font.SysFont(None,36)
font12 = pygame.font.SysFont(None,36)

music = pygame.mixer.Sound("OutThere.ogg")

score = 0


player_x = 40
player_y = 40
player_size = 40
color = 0,100,255
player_speed_x = 3
player_speed_y = 3
player_speed  =3

enemy_x = 690
enemy_y = 690
enemy_size = 60
enemy_color = 255,100,0
enemy_speed = 1

coin_x = 375
coin_y = 375
coin_size = 10
coin_color = 255,150,0



space = pygame.image.load("fon.jpg")
space = pygame.transform.scale(space,(750,750))

coin = pygame.image.load("coin_30.png")
coin = pygame.transform.scale(coin,(20,20))

blue = pygame.image.load("ufoBlue.png")
blue = pygame.transform.scale(blue,(80,80))

red = pygame.image.load("ufoRed.png")
red = pygame.transform.scale(red,(120,120))


running = True 
while running:
    for event in pygame.event.get():     
        if event.type == pygame.QUIT:
            running = False

    music.play()
    music.set_volume(0.5)

    if player_x > 750 - player_size:
        player_x = 750 - player_size
    if player_x < player_size:
        player_x = player_size

    if player_y > 750 - player_size:
        player_y = 750 - player_size
    if player_y < player_size:
        player_y = player_size


    if enemy_x > 750 - enemy_size:
        enemy_x = 750 - enemy_size
    if enemy_x < enemy_size:
        enemy_x = enemy_size

    if enemy_y > 750 - enemy_size:
        enemy_y = 750 - enemy_size
    if enemy_y < enemy_size:
        enemy_y = enemy_size

    attempts = 1

    if player_x > enemy_x:
        enemy_x+=enemy_speed
    if player_x < enemy_x:
        enemy_x-=enemy_speed

    if player_y > enemy_y:
        enemy_y+=enemy_speed
    if player_y < enemy_y:
        enemy_y-=enemy_speed

    if abs(player_x-enemy_x)<20 and abs(player_y-enemy_y)<20:
            running = False
            
   
    if abs(player_x-coin_x)<20 and abs(player_y-coin_y)<20:
        score+=attempts
        enemy_speed+=0.075
        coin_x = random.randint(50,700)
        coin_y = random.randint(50,700)


    key = pygame.key.get_pressed()
    if key[pygame.K_w]:
        player_y-=player_speed_y
    if key[pygame.K_s]:
        player_y+=player_speed_y
    if key[pygame.K_a]:
        player_x-=player_speed_x
    if key[pygame.K_d]:
        player_x+=player_speed_x

    screen.blit(space,(0,0))
    

    pygame.draw.circle(screen,color,(player_x,player_y),player_size)
    pygame.draw.circle(screen,enemy_color,(enemy_x,enemy_y),enemy_size)
    pygame.draw.circle(screen,coin_color,(coin_x,coin_y),coin_size)

    screen.blit(coin,(coin_x-10,coin_y-10))

    screen.blit(blue,(player_x-40,player_y-40))

    screen.blit(red,(enemy_x-60,enemy_y-60))
    


    text1 = font1.render("Escape the Hunter",True,(255,255,255))
    screen.blit(text1,(10,10))

    if score < 20:
        text2 = font2.render("Score:"+str(score),True,(255,255,255))
        screen.blit(text2,(10,50))

    text3 = font3.render("x "+str(player_x),True,(255,255,255))
    screen.blit(text3,(670,40))

    text4 = font4.render("y "+str(player_y),True,(255,255,255))
    screen.blit(text4,(670,70))

    text5 = font5.render("Your coordinates:",True,(255,255,255))
    screen.blit(text5,(540,10))

    

    text9 = font9.render("Keys: WASD",True,(255,255,255))
    screen.blit(text9,(10,710))

    if score < 20:
        win = False
    elif score >= 20:
        win = True
    if win:
        text10 = font10.render("Win!",True,(0,255,0))
        screen.blit(text10,(340,340))
        player_speed_x = 0
        player_speed_y = 0
        enemy_speed = 0

    text11 = font11.render("Enemy speed:"+str(enemy_speed),True,(255,255,255))
    screen.blit(text11,(550,670))

    text12 = font12.render("Your speed: "+str(player_speed),True,(255,255,255))
    screen.blit(text12,(550,710))
    
    pygame.display.update()
pygame.quit()



