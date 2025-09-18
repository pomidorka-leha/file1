import pygame
import time
print("привет")
print("ты-белорус?")
print("56=да---*54=нет")
a = int(input())
pygame.mixer.init()
sound_file = pygame.mixer.Sound( 'C:/Users/ALEXEY/Downloads/national_anthem_of_belarus_official_instrumental.mp3') 
if a > 55 :sound_file.play() 
if a > 55 :print("спявай")
elif a <55 : print("МНОГОЕ ТЕРЯЕШЬ")
time.sleep(40)
