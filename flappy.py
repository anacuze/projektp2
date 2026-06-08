import pygame
import random

# pokretanje pygamea
pygame.init()

screen = pygame.display.set_mode((400, 600))
pygame.display.set_caption("Flappy")

CRNA = (0, 0, 0)
BIJELA = (255, 255, 255)
ZUTA = (255, 255, 0)
ZELENA = (50, 168, 82)       
ZELENA_TAMNA = (30, 120, 55)  
CRVENA = (255, 0, 0)

# sat koji kontrolira da je na 60 FPS
clock = pygame.time.Clock()

# Varijable ptice
ptica_x = 80        
ptica_y = 300       #vertikalna pozicija (mijenja se)
ptica_brzina = 0        #brzina ptice (+ pada, - leti gore)
gravitacija = 0.5   #povecavanje brzine svaki frame
animacija = 0       # polozaj krila
animacija_brzina = 0  # brojac frameova za krila


cijev_x = 400      # desno
cijev_visina = 150     # visina gornje cijevi
praznina = 150   
cijev_brzina = 3   # brzina cijevi


pygame.mixer.init() #pali audio sistem
zvuk_skoka = pygame.mixer.Sound("boing.wav") #ucitava 


bodovi = 0
game_over = False
start = False


try:
    with open("highscore.txt", "r") as f:
        high_score = int(f.read())
except:
    high_score = 0  

oblaci = [
    [300, 50],
    [150, 100],
    [400, 80]
]

pozadina = pygame.image.load("pozadina.jpg")
pozadina = pygame.transform.scale(pozadina, (400, 600))

font = pygame.font.SysFont("Arial", 40)

#tekst sa sjenom
def crtaj_tekst(tekst, boja, x, y):
    sjena = font.render(tekst, True, CRNA)  
    screen.blit(sjena, (x + 2, y + 2))      
    pravi = font.render(tekst, True, boja)  
    screen.blit(pravi, (x, y))

running = True
while running:

    # Obrada događaja
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:      #pritisak bilo koje tipke i provjera je li space
            if event.key == pygame.K_SPACE:
                if not start:
                    start = True            #pokretanje igre
                elif game_over:
                    #restart igre
                    ptica_y = 300
                    ptica_brzina = 0
                    cijev_x = 400
                    bodovi = 0
                    cijev_brzina = 3
                    game_over = False
                    start = False
                else:
                    ptica_brzina = -8       
                    zvuk_skoka.play()

    if not game_over and start:

        # Gravitacija i kretanje ptice
        ptica_brzina = ptica_brzina + gravitacija
        ptica_y = ptica_y + ptica_brzina

        if ptica_y >= 570:    #pod 
            game_over = True
            if bodovi > high_score:
                high_score = bodovi
                with open("highscore.txt", "w") as f:
                    f.write(str(high_score))

        if ptica_y <= 0:     #plafon
            game_over = True
            if bodovi > high_score:
                high_score = bodovi
                with open("highscore.txt", "w") as f:
                    f.write(str(high_score))

        #sudar s cijevi
        if ptica_x + 30 > cijev_x and ptica_x < cijev_x + 50:  #je li desni rub ptice prešao lijevi rub cijevi i obrnuto
            if ptica_y < cijev_visina or ptica_y + 30 > cijev_visina + praznina:   # udarila u gornju ili donju cijev
                game_over = True
                if bodovi > high_score:
                    high_score = bodovi
                    with open("highscore.txt", "w") as f:
                        f.write(str(high_score))

        #pomicanje cijevi
        cijev_x = cijev_x - cijev_brzina

   
        if cijev_x < -50:
            cijev_x = 400
            bodovi = bodovi + 1
            cijev_visina = random.randint(50, 300)
            cijev_brzina = cijev_brzina + 0.3



    #pozadina
    screen.blit(pozadina, (0, 0))

    #oblaci
    for oblak in oblaci:
        if not game_over and start:
            oblak[0] = oblak[0] - 1 # pomicanje oblaka lijevo svaki frame
            if oblak[0] < -100:
                oblak[0] = 500
        pygame.draw.ellipse(screen, BIJELA, (oblak[0], oblak[1], 80, 40))  #crtanje oblaka
        pygame.draw.ellipse(screen, BIJELA, (oblak[0] + 20, oblak[1] - 20, 50, 40))

    #gornja cijev
    pygame.draw.rect(screen, ZELENA, (cijev_x, 0, 50, cijev_visina))
    pygame.draw.rect(screen, ZELENA, (cijev_x - 5, cijev_visina - 20, 60, 20))
    pygame.draw.ellipse(screen, ZELENA, (cijev_x - 5, cijev_visina - 25, 60, 20))
    pygame.draw.rect(screen, ZELENA_TAMNA, (cijev_x + 35, 0, 10, cijev_visina))

    #donja cijev
    pygame.draw.rect(screen, ZELENA, (cijev_x, cijev_visina + praznina, 50, 600))
    pygame.draw.rect(screen, ZELENA, (cijev_x - 5, cijev_visina + praznina, 60, 20))
    pygame.draw.ellipse(screen, ZELENA, (cijev_x - 5, cijev_visina + praznina + 5, 60, 20))
    pygame.draw.rect(screen, ZELENA_TAMNA, (cijev_x + 35, cijev_visina + praznina, 10, 600))

    #tijelo ptice
    pygame.draw.rect(screen, ZUTA, (ptica_x, ptica_y, 30, 30))

    #krila i animacija
    if start and not game_over:
        animacija_brzina += 1 #brojac frameova za animaciju krila
        if animacija_brzina > 8:    #nakon 8 frameova promjeni polozaj krila
            animacija_brzina = 0
            animacija = (animacija + 1) % 3

    if animacija == 0:        #krila gore
        pygame.draw.polygon(screen, BIJELA, [
            (ptica_x, ptica_y),
            (ptica_x - 15, ptica_y - 15),
            (ptica_x + 15, ptica_y)
        ])
    elif animacija == 1:      #sredini
        pygame.draw.polygon(screen, BIJELA, [
            (ptica_x, ptica_y + 10),
            (ptica_x - 15, ptica_y),
            (ptica_x + 15, ptica_y + 10)
        ])
    else:                     #dolje
        pygame.draw.polygon(screen, BIJELA, [
            (ptica_x, ptica_y + 20),
            (ptica_x - 15, ptica_y + 15),
            (ptica_x + 15, ptica_y + 20)
        ])

    # oko
    pygame.draw.circle(screen, CRNA, (ptica_x + 22, ptica_y + 8), 4)

    # bodovi
    crtaj_tekst("Bodovi: " + str(bodovi), BIJELA, 10, 10)

    if not start:
        crtaj_tekst("Flappy Bird", ZUTA, 90, 200)
        crtaj_tekst("Pritisni Space", BIJELA, 70, 270)
        crtaj_tekst("za start!", BIJELA, 120, 320)

    if game_over:
        crtaj_tekst("Game Over!", CRVENA, 100, 200)
        crtaj_tekst("Bodovi: " + str(bodovi), BIJELA, 120, 260)
        crtaj_tekst("Rekord: " + str(high_score), ZUTA, 110, 320)
        crtaj_tekst("Klikni space za", BIJELA, 70, 380)
        crtaj_tekst("novu igru!", BIJELA, 110, 420)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()