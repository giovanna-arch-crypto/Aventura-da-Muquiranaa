def soma(num, total):
    total+= num
    return total
import pygame
import random
from src.player import Player
'''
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
'''
def draw_cupons(cupons,funcao,tela):
    if funcao > 0:
        pygame.draw.rect(tela, cupons["corboa"], cupons.rect)
    else:
        pygame.draw.rect(tela, cupons["corruim"], cupons.rect)
def movimento(cupons, dt):
        cupons["vy"] += cupons["gravidade"] * dt #aumenta a velocidade de acordo com a gravidade
        cupons["y"] += cupons["vy"] * dt #aplica a velocidade na posição do y
        cupons.rect.cupons["y"] = cupons["y"] #atualiza o retângulo para a posição correspondente
        if cupons["y"] > 425:
            cupons["x"] = random.randint(0, 550)
            cupons["y"] = random.randint(-700, -50)
            cupons["vy"] = 180.0
            cupons["funcao"] = random.choice([10,25,50,-10,-25])
            cupons.rect.cupons["x"] = cupons["x"]
            cupons.rect.cupons["y"] = cupons["y"]
cupons = {
    #posições
    "funcao": random.choice([10,25,50,-10,-25]), #pra escolher uma função aleatória dentro do vetor
    "x": random.randint(0, 550), #pra aparecer em cantos aleatórios
    "y": random.randint(-700, -50),
    #dimensões
    "largura": 10,
    "altura": 20,
    #velocidade inicial
    "vy": 180.0,
    #gravidade
    "gravidade": 400.0,
    #cor
    "corboa": (0, 255, 0),
    "corruim": (220, 20, 60),
    #funções
    "desenho": draw_cupons,
    "movimento": movimento,
}
cupons.rect = pygame.rect (
    cupons["x"],
    cupons["y"],
    cupons["largura"],
    cupons["altura"],
)