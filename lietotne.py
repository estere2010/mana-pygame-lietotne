merkis =int(input("Ievadi, līdz cik punktiem gribi spēlēt: "))
import pygame
pygame.init()

PLATUMS = 600
AUGSTUMS = 400
FONA_KRASA = (25, 30, 45)        # Tumši zils fons (R, G, B)
SPELETAJA_KRASA = (50, 200, 120) # Zaļš spēlētājs
TEKSTA_KRASA = (255, 255, 255)   # Balts teksts
ATRUMS = 5                       # Spēlētāja kustības ātrums

ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("SPĒLE")
pulkstenis = pygame.time.Clock()
fonts = pygame.font.SysFont("Arial", 24, bold=True)

speletaja_bilde = pygame.image.load("masina_opengameart.png.png")
speletaja_bilde = pygame.transform.scale(speletaja_bilde, (40, 40))

speletajs = pygame.Rect(40, 180, 40, 40)
siena = pygame.Rect(280, 80, 40, 240)
finiss = pygame.Rect(520, 0, 40, 400)

punkti = 0
dzivibas = 3

#Spēles cikls
darbojas = True
while darbojas:
        for notikums in pygame.event.get():
            if notikums.type == pygame.QUIT:
                darbojas = False

        taustini = pygame.key.get_pressed()
        if taustini[pygame.K_LEFT]:
                speletajs.x -= 5
        if taustini[pygame.K_RIGHT]:
                speletajs.x += 5
        if taustini[pygame.K_UP]:
                speletajs.y -= 5
        if taustini[pygame.K_DOWN]:
                speletajs.y += 5

        if speletajs.colliderect(siena):
            dzivibas -= 1
            speletajs.x = 40
            speletajs.y = 180
        if dzivibas == 0:
            print("Zaudēji! Beidzās dzīvības.")
            darbojas = False

        if speletajs.colliderect(finiss):
            punkti += 1
            speletajs.x = 40
            speletajs.y = 180
            if punkti == merkis:
                print(f"APSVEICU! Tu sasniedzi {merkis} punktus un uzvarēji!")
                darbojas = False

        ekrans.fill((30, 30, 50))
        pygame.draw.rect(ekrans, (220, 50, 50), siena)
        pygame.draw.rect(ekrans, (50, 200, 100), finiss)
        ekrans.blit(speletaja_bilde, speletajs)

        teksts = fonts.render(f"Punkti: {punkti}/{merkis}   Dzīvības: {dzivibas}", True, (255, 255, 255))
        ekrans.blit(teksts, (15, 15))

        pygame.display.flip()
        pulkstenis.tick(60)

pygame.quit()