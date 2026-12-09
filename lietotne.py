Sveika, pasaule! Drīz te būs mans pygame spēle!

import pygame
import random
pygame.init()

PLATUMS = 400
AUGSTUMS = 400
FONA_KRASA = (25, 30, 45)        # Tumši zils fons (R, G, B)
SPELETAJA_KRASA = (50, 200, 120) # Zaļš spēlētājs
TEKSTA_KRASA = (255, 255, 255)   # Balts teksts
ATRUMS = 5                       # Spēlētāja kustības ātrums

ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("SPĒLE")
fonts = pygame.font.SysFont("Arial", 24, bold=True)

izveles = ["Akmens", "Sķēres", "Papīrīts"]
speletaja_punkti = 0
datora_punkti = 0
uzvarai_vajag = int(input("Ievadi, līdz cik punktiem gribi spēlēt: "))