import pygame
import sys
from interface import *

menu_actual = menu_inicial
menu_actual.dibujar_en_pantalla()

reloj = pygame.time.Clock()
FPS = 30

indice = 0

jugando = True
#bucle principal
while jugando:
    reloj.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jugando = False 
            sys.exit()
            pygame.quit()#cierra todos los componenetes de pygame
            
    #---DIBUJAR MENU---
    
    menu_actual = cambiar_menu(interfaz, menu_actual)

    
    pygame.display.update()
