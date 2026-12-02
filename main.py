import pygame
pygame.init

largura = 800
altura = 600

tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Muquirana Life")

preto = (0, 0, 0)

rodando = True
relogio = pygame.time.Clock()

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
tela.fill(preto)

pygame.display.flip()

relogio.tick(60)

pygame.quit