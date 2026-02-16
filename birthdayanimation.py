import pygame

pygame.init()
WIDTH = 600
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH , HEIGHT))
pygame.display.set_caption("Birthday animation")
bg3 = pygame.image.load(r"birthdayanimation\images\bdaycake.jpg" )
bg2 = pygame.image.load(r"birthdayanimation\images\fetti.jpg" )
bg1 = pygame.image.load(r"birthdayanimation\images\aabbcc.jpg")
run = True
while run == True :

    screen.blit(bg2,(0,0))
    font = pygame.font.SysFont("jokerman", 100 )
    text = font.render("hello" , True , "blue")
    screen.blit(text , (WIDTH//2-150,HEIGHT//2)) 
    pygame.display.update()
    pygame.time.delay(2500)
   
    screen.blit(bg1,(0,0))
    font = pygame.font.SysFont("gloucesterextracondensed", 100 )
    text = font.render("    hello" , True , "grey")
    screen.blit(text , (WIDTH//2-150,HEIGHT//2)) 
    pygame.display.update()
    pygame.time.delay(2500)
  
    screen.blit(bg3,(0,0))
    font = pygame.font.SysFont("symbol", 100 )
    text = font.render("hpybd" , True , "blue")
    screen.blit(text , (WIDTH//2-150,HEIGHT//2)) 
    pygame.display.update()
    pygame.time.delay(2500)
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    
    pygame.display.update()

