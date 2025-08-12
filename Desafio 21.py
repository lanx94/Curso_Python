#from playsound import playsound

#playsound('TESTE.mp3')

import pygame
pygame.mixer.init()
pygame.mixer.music.load('Maid with the Flaxen Hair.mp3')
pygame.mixer.music.play()
input()
pygame.event.wait()
