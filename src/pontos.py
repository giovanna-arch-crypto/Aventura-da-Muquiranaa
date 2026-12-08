#5 cupons, 3 cupons de ganhar e 2 de perder. Cada cupom é um def, e no final faz um vetor com todos os cupons dentro
def cupom10(total):
    #colocar a fisica do cupom e tal, mas acho que dá pra usar um def nisso, sla
    total += 10
    pygame.sprite.spritecollide()
    return total
def cupom25(total):
    total += 25
    return total
def cupom50(total):
    total += 50
    return total
def cupom50n(total):
    total -= 50
    return total
def cupom10n(total):
    total -= 10
    return total
cupons = [cupom10,cupom25,cupom50,cupom10n,cupom50n]

import pygame
import random
from src.player import Player

class Cupons(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.funcao = random.choice(cupons) #pra escolher uma função aleatória dentro do vetor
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
        self.cor = (0, 255, 0)
        
        #retangulo
        self.rect = pygame.Rect(
            self.x,
            self.y,
            self.largura,
            self.altura,
        )
    def draw(self, tela):
        pygame.draw.rect(tela, self.cor, self.rect)
    def movimento(self, dt):
        self.vy += self.gravidade * dt #aumenta a velocidade de acordo com a gravidade
        self.y += self.vy * dt #aplica a velocidade na posição do y
        self.rect.y = self.y #atualiza o retângulo para a posição correspondente
        if self.y > 425:
            self.x = random.randint(0, 550)
            self.y = random.randint(-700, -50)
            self.vy = 180.0
            
            self.rect.x = self.x
            self.rect.y = self.y

            self.funcao = random.choice(cupons)