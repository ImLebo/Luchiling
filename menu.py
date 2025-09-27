import pygame

class Menu:
    def __init__(self, nombre_menu, pantalla, fondo):
        self.nombre_menu = nombre_menu
        self.fondo = pygame.image.load(fondo)
        self.fondo = pygame.transform.scale(self.fondo, (800, 600))
        self.pantalla = pantalla
        self.inputs = []
        self.botones = []
        self.boton_volumen = []

    def agregar_botones(self, botones):
        self.botones.extend(botones)

    def agregar_inputs(self, inputs):
        self.inputs.extend(inputs)

    def agregar_volumen(self, boton):
        self.boton_volumen.extend(boton)

    def manejar_eventos(self):
        for boton in self.botones:
            boton_clickeado = boton.detectar_click()
            if boton_clickeado != None:
                return boton_clickeado
       
    def dibujar_en_pantalla(self):
        self.pantalla.blit(self.fondo, (0,0))
        for boton in self.botones:
            boton.dibujar_en_pantalla()
        for input in self.inputs:
            input.dibujar_en_pantalla()
        for boton_volumen in self.boton_volumen:
            boton_volumen.dibujar_en_pantalla()
