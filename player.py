import pygame
class Player:
    def __init__(self):
        #posições
        self.x = 300
        self.y = 400
        #dimensões
        self.largura = 32
        self.altura = 48
        #velocidade
        self.velocidade = 3
        #cor
        self.cor = (255, 217, 0)
        #retangulo
        self.rect = pygame.Rect(
            self.x,
            self.y,
            self.largura,
            self.altura,
        )
        #movimentação
    def move(self):
        #movimentação A D
        teclas = pygame.key.get_pressed()
        if teclas [pygame.K_d]:
            self.rect.x += self.velocidade
        if teclas [pygame.K_a]:
            self.rect.x -= self.velocidade
    #desenha o personagem na tela
    def draw(self, tela):
        pygame.draw.rect(tela, self.cor, self.rect)