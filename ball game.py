import pygame
import sys
#Initialize pygame
pygame.init()
#setting up window
width=700
height=500
screen=pygame.display.set_mode((width,height))
pygame.display.set_caption("Bonucy ball")
#setting up color
white=(255,255,255)
red=(255,0,0)
blue= (0,0,255)
black=(0,0,0)

#setting up the paddle
paddlew=10
paddleh=85
leftpaddle=pygame.Rect(50,height//2-paddleh//2,paddlew,paddleh)
rigthpaddle=pygame.Rect(width-50,height//2-paddleh//2,paddlew,paddleh)
#setting up ball
radius= 15
ball=pygame.Rect(width//2-radius,height//2-radius,radius*2,radius*2)

speedx=3
speedy=2
paddlespeed=5
clock=pygame.time.Clock()
scoreleft=0
scoreright=0
#loop for ball
while True:

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()    
    #moving the paddle
    keys=pygame.key.get_pressed()
    if keys[pygame.K_w]and leftpaddle.top>0:
        leftpaddle.y= leftpaddle.y-paddlespeed
    if keys[pygame.K_s]and leftpaddle.bottom<height:
        leftpaddle.y= leftpaddle.y+paddlespeed
    if keys[pygame.K_UP]and rigthpaddle.top>0:
        rigthpaddle.y= rigthpaddle.y-paddlespeed
    if keys[pygame.K_DOWN]and rigthpaddle.bottom<height:
        rigthpaddle.y= rigthpaddle.y+paddlespeed
    
    #moving the ball
    ball.x=ball.x+speedx
    ball.y=ball.y+speedy
    #bounce of paddle
    if ball.top<=0 or ball.bottom>=height:
        speedy=-speedy
    if ball.colliderect(leftpaddle)or ball.colliderect(rigthpaddle):
        speedx=-speedx
    #scoring
    if ball.left<=0:
        scoreright=scoreright+1
        ball.center=(width//2,height//2)
        speedx=-speedx
    if ball.right>=width:
        scoreleft=scoreleft+1
        ball.center=(width//2,height//2)
        speedx=-speedx
    
  
    #drawing the ball
    screen.fill(white)
    pygame.draw.rect(screen,blue,leftpaddle)
    pygame.draw.rect(screen,blue,rigthpaddle)            
    pygame.draw.ellipse(screen,red,ball)
        
    
    
    #display scores
    font=pygame.font.SysFont("Arial",25)
    lefttext=font.render(str(scoreleft),True,blue)
    righttext=font.render(str(scoreright),True,blue)
    screen.blit(lefttext,(width//4,20))
    screen.blit(righttext,(width*3//4,20))
    #drawing paddle
    pygame.display.flip()
    clock.tick(60)
    
    
    
    
        
    
    
            
    
 









