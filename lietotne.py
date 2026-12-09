Sveika, pasaule! Drīz te būs mans pygame spēle!

import pygame
import random
pygame.init()

PLATUMS = 400
AUGSTUMS = 400
FONA_KRASA = (25, 30, 45)        # Tumši zils fons (R, G, B)
SPELETAJA_KRASA = (50, 200, 120) # Zaļš spēlētājs
MONETAS_KRASA = (255, 215, 0)    # Zelta monēta
TEKSTA_KRASA = (255, 255, 255)   # Balts teksts
ATRUMS = 5                       # Spēlētāja kustības ātrums
