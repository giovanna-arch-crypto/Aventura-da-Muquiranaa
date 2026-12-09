import pygame
import random
def criar_cupom():
    cupom = {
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
    }
    cupom["rect"] = pygame.Rect (
        cupom["x"],
        cupom["y"],
        cupom["largura"],
        cupom["altura"],
    )
    return cupom
def movimento(cupom, dt):
        cupom["vy"] += cupom["gravidade"] * dt #aumenta a velocidade de acordo com a gravidade
        cupom["y"] += cupom["vy"] * dt #aplica a velocidade na posição do y
        cupom["rect"].y = cupom["y"] #atualiza o retângulo para a posição correspondente
        if cupom["y"] > 425:
            cupom["x"] = random.randint(0, 550)
            cupom["y"] = random.randint(-700, -50)
            cupom["vy"] = 180.0
            cupom["funcao"] = random.choice([10,25,50,-10,-25])
            cupom["rect"].x = cupom["x"]
            cupom["rect"].y = cupom["y"]
def draw_cupom(cupom,funcao,tela):
    if funcao > 0:
        pygame.draw.rect(tela, cupom["corboa"], cupom["rect"])
    else:
        pygame.draw.rect(tela, cupom["corruim"], cupom["rect"])
def soma(num, total):
    total+= num
    return total