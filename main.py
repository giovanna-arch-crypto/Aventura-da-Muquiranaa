import pygame
pygame.init

#janela
largura = 800
altura = 600
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Muquirana Life")

preto = (0, 0, 0)

rodando = True
relogio = pygame.time.Clock()

#personagem
from player import Player
player = Player()
while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
    player.move()
    tela.fill(preto)
    player.draw(tela)
    pygame.display.flip()
    relogio.tick(60)

pygame.quit