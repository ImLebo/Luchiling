import pygame
from upload_images import *
from menu import Menu
from button import Boton
from prueba import *



pygame.init()

tamaño = (800, 600)


pantalla = pygame.display.set_mode(tamaño)
pygame.display.set_caption("Juego Pygame")

class Interfaz:
    def __init__(self, pantalla):
        self.menus = []
        self.pantalla = pantalla
   
    def agregar_menu(self, menus):
        self.menus.extend(menus)

    def manejar_interfaz(self, menu:Menu):
        if menu in self.menus:
            menu.dibujar_en_pantalla()
            boton_clickeado = menu.manejar_eventos()
            if boton_clickeado != None:
                return boton_clickeado

#--------------------------------------------------------------------------------#
interfaz = Interfaz(pantalla)

#Menu Inicial
menu_inicial = Menu('Inicio', pantalla, fondo_inicial_img)
boton_inicial = Boton(239, 392, 322, 110, boton_inicial_img, 'iniciar', pantalla)
menu_inicial.agregar_botones([boton_inicial])

#Menu modulos
menu_modulos = Menu('Modulos', pantalla, fondo_modulos_img)
boton_vocabulary = Boton(243, 209, 314, 104.08, boton_vocabulary_img, 'vocabulary', pantalla)
boton_listening = Boton(243, 342, 314, 104.08, boton_listening_img, 'listening', pantalla)
boton_speaking = Boton(243, 474, 314, 104.08, boton_speaking_img, 'speaking', pantalla)
menu_modulos.agregar_botones([boton_speaking, boton_listening, boton_vocabulary])

#Menu vocabulario
menu_vocabulario = Menu('Vocabulario', pantalla, fondo_vocabulario_img)
boton_do_does = Boton(277,273, 233.37, 88, boton_do_does_img, './resources/pdf/prueba.pdf', pantalla)
boton_atras = Boton(676, 491, 92, 89, boton_back_img, 'atras', pantalla)
menu_vocabulario.agregar_botones([boton_do_does, boton_atras])

#Menu listening
menu_listening = Menu('Listening', pantalla, fondo_listening_img)
botones = Boton(277, 273, 239.37, 288, botones_grupo_test, 'none', pantalla)
boton_atras = Boton(676, 491, 92, 89, boton_back_img, 'atras', pantalla)
menu_listening.agregar_botones([botones, boton_atras])

#Menu speaking
menu_speaking = Menu('Speaking', pantalla, "./resources/img/vista_5/Escena 5.png")
botones_2 = Boton(277, 273, 239.37, 288, "./resources/img/vista_5/Group 3.png", '', pantalla)
boton_atras = Boton(676, 491, 92, 89, boton_back_img, 'atras', pantalla)
menu_speaking.agregar_botones([botones_2, boton_atras])

interfaz.agregar_menu([menu_inicial, menu_modulos, menu_vocabulario, menu_vocabulario, menu_listening, menu_speaking])

def cambiar_menu(interfaz, menu_actual):
    accion = interfaz.manejar_interfaz(menu_actual)  # Guarda el resultado de manejar_interfaz
    
    if accion == "iniciar":
        menu_actual = menu_modulos
    elif accion == "atras":
        menu_actual = menu_modulos
    elif accion == "vocabulary":
        menu_actual = menu_vocabulario
    elif accion == "listening":
        menu_actual = menu_listening
    elif accion == "speaking":
        menu_actual = menu_speaking
    elif accion == "./resources/pdf/prueba.pdf":
        abrir_pdf("resources\pdf\prueba.pdf")  # Usa la versión con hilos
        print("Abriendo PDF...")
        
    return menu_actual
