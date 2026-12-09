def soma(num, total):
    total+= num
    return total
import pygame
import random
from src.player import Player

class Cupons(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.funcao = random.choice([10,25,50,-10,-25]) #pra escolher uma função aleatória dentro do vetor
        #posições
        self.x = random.randint(0, 550) #pra aparecer em cantos aleatórios
        self.y = random.randint(-700, -50)
        #dimensões
        self.largura = 10
        self.altura = 20
        #velocidade inicial
        self.vy = 180.0  
        #gravidade
        self.gravidade = 400.0
        #cor
        self.corboa = (0, 255, 0)
        self.corruim = (220, 20, 60)
        #retangulo
        self.rect = pygame.Rect(
            self.x,
            self.y,
            self.largura,
            self.altura,
        )
    def draw(self, funcao,tela):
        if funcao > 0:
            pygame.draw.rect(tela, self.corboa, self.rect)
        else:
            pygame.draw.rect(tela, self.corruim, self.rect)
    def movimento(self, dt):
        self.vy += self.gravidade * dt #aumenta a velocidade de acordo com a gravidade
        self.y += self.vy * dt #aplica a velocidade na posição do y
        self.rect.y = self.y #atualiza o retângulo para a posição correspondente
        if self.y > 425:
            self.x = random.randint(0, 550)
            self.y = random.randint(-700, -50)
            self.vy = 180.0
            self.funcao = random.choice([10,25,50,-10,-25])
            self.rect.x = self.x
            self.rect.y = self.y
    def morte(self):
        Cupons.kill()