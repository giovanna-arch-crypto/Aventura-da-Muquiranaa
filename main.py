import pygame
pygame.init()

#janela
largura = 800
altura = 600
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Muquirana Life")

preto = (0, 0, 0)

rodando = True
relogio = pygame.time.Clock()

#personagem
from src.player import Player
player = Player()

#cupons
from src.pontos import cupons, soma
grupo_cupons = pygame.sprite.Group()
for i in range(4):
    cupom = cupons
    grupo_cupons.add(cupons) #vai criar um grupo que vai armazenar os 4 cupons

#pontuação
total = 0
fonte = pygame.font.Font(None, 36) #pra mostrar a pontuação na tela

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
    player.move()
    dt = relogio.tick(60) / 1000.0
    tela.fill(preto)
    texto = fonte.render(f"Pontuação: {total}", True, (255, 255, 255))
    tela.blit(texto, (10, 10))
    for cupom in grupo_cupons:
        cupom.movimento(dt)
        cupom.draw(cupom.funcao,tela)
        if player.rect.colliderect(cupom.rect):
            total = soma(cupom.funcao,total)
            cupom.kill()
            cupom = cupons()
            grupo_cupons.add(cupons)
        if total >= 500:
            cupom.kill()
        if total < 0:
            cupom.kill()
            
    player.draw(tela)
    pygame.display.flip()
    

pygame.quit