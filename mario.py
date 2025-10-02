import pyautogui,time,pygame
pygame.init()
W,H=pyautogui.size()
canvas=pygame.display.set_mode((W,H))
pygame.display.set_caption("Mario vs Bowser")
bg=pygame.transform.scale(pygame.image.load("mariobg.jpg"),(W,H))
mw,mh=200,250
bw,bh=200,300
bowser=pygame.transform.scale(pygame.image.load("bowser.png"),(bw,bh))
mario=pygame.transform.scale(pygame.image.load("mario1.png"),(mw,mh))
bowser=pygame.transform.rotate(bowser,-0)
mario=pygame.transform.rotate(mario,0)
border=pygame.Rect(W/2-10,0,20,H)

def display(blue,green):
    canvas.blit(bg,(0,0))
    pygame.draw.rect(canvas,"blue",blue)
    pygame.draw.rect(canvas, "green",green)
    canvas.blit(bowser,(green.x, green.y))
    canvas.blit(mario,(blue.x, blue.y))

    pygame.draw.rect(canvas,"black",border)

def handleplayers(keypressed,blue,green):
    if keypressed[pygame.K_RIGHT] and green.x+green.width<W:
        green.x+=10
    if keypressed[pygame.K_LEFT] and green.x>border.x+border.width:
        green.x-=10
    if keypressed[pygame.K_UP] and green.y>0:
        green.y-=10    
    if keypressed[pygame.K_DOWN] and green.y+green.height<H:
        green.y+=10
    if keypressed[pygame.K_d] and blue.x + blue.width < border.x:
        blue.x+=10
    if keypressed[pygame.K_a] and blue.x>0:
        blue.x-=10
    if keypressed[pygame.K_w] and blue.y>0:
        blue.y-=10
    if keypressed[pygame.K_s] and blue.y+blue.height<H:
        blue.y+=10



def main():
    green=pygame.Rect(W-200,H/2,mw,mh)
    blue=pygame.Rect(100,H/2,bw,bh)
    while 1:
        display(blue,green)
        for i in pygame.event.get():
            if i.type==pygame.QUIT:
                pygame.quit()
        keypressed=pygame.key.get_pressed()
        handleplayers(keypressed,blue,green)

        pygame.display.update()
main()