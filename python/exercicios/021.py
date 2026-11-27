#AULA 08 - faça um program em Python que abra e reproduza um arquivo MP3.

import pygame

pygame.init()

pygame.mixer.music.load('exerciciosPython/musica.mp3')
pygame.mixer.music.play()
pygame.event.wait()
input('Pressione ENTER parar parar a música...')