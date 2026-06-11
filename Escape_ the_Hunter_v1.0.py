import random
import pygame
pygame.init()
screen = pygame.display.set_mode((750,750))
pygame.display.set_caption("Убеги от охотника")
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

score = 0
color1 = ((255,255,255))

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
coin_color = 255,200,10

super_coin_x = 375
super_coin_y = 375
super_coin_size = 10
super_coin_color = 10,255,255

running = True 
while running:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                color1=(255,0,0)
                
            if event.key == pygame.K_g:
                color1=(0,255,0)
                
            if event.key == pygame.K_b:
                color1=(0,0,255)
                
            if event.key == pygame.K_f:
                color1=(255,255,255)

       

            
                
               
                
        if event.type == pygame.QUIT:
            running = False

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
        enemy_speed+=0.060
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

    screen.fill((color1))
   

    pygame.draw.circle(screen,color,(player_x,player_y),player_size)
    pygame.draw.circle(screen,enemy_color,(enemy_x,enemy_y),enemy_size)
    pygame.draw.circle(screen,coin_color,(coin_x,coin_y),coin_size)

    


    text1 = font1.render("Убеги от охотника",True,(0,0,0))
    screen.blit(text1,(10,10))

    if score < 20:
        text2 = font2.render("Score:"+str(score),True,(0,0,0))
        screen.blit(text2,(10,35))

    text3 = font3.render("x "+str(player_x),True,(0,0,0))
    screen.blit(text3,(10,685))

    text4 = font4.render("y "+str(player_y),True,(0,0,0))
    screen.blit(text4,(10,720))

    text5 = font5.render("Ваши координаты:",True,(0,0,0))
    screen.blit(text5,(10,650))

    text6 = font6.render("x "+str(enemy_x),True,(0,0,0))
    screen.blit(text6,(680,685))

    text7 = font7.render("y "+str(enemy_y),True,(0,0,0))
    screen.blit(text7,(680,720))

    text8 = font8.render("Координаты врага: ",True,(0,0,0))
    screen.blit(text8,(500,650))

    text9 = font9.render("Клавиши: R,G,B,F",True,(0,0,0))
    screen.blit(text9,(460,10))

    if score < 20:
        win = False
    elif score >= 20:
        win = True
    if win:
        text10 = font10.render("Победа!",True,(0,255,0))
        screen.blit(text10,(35,350))
        player_speed_x = 0
        player_speed_y = 0
        enemy_speed = 0

    text11 = font11.render("enemy speed:"+str(enemy_speed),True,(0,0,0))
    screen.blit(text11,(300,45))

    text12 = font12.render("your speed: "+str(player_speed),True,(0,0,0))
    screen.blit(text12,(300,645))
    
    pygame.display.update()
pygame.quit()



