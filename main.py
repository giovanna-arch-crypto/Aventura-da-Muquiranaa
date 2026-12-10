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
from src.player import Player, move, draw, animar

#cupons
from src.pontos import criar_cupom, movimento, draw_cupom, soma
grupo_cupons = []
for i in range(4):
    cupom = criar_cupom()
    grupo_cupons.append(cupom) #vai criar um grupo que vai armazenar os 4 cupons

#pontuação
total = 0
fonte = pygame.font.Font(None, 36) #pra mostrar a pontuação na tela

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
    move(Player)
    dt = relogio.tick(60) / 1000.0
    tela.fill(preto)
    texto = fonte.render(f"Pontuação: {total}", True, (255, 255, 255))
    tela.blit(texto, (10, 10))
    for i, cupom in enumerate(grupo_cupons):
        movimento(cupom, dt)
        draw_cupom(cupom, cupom["funcao"],tela)
        if Player["rect"].colliderect(cupom["rect"]):  
            total = soma(cupom["funcao"],total)
            grupo_cupons[i] = criar_cupom()
        if total >= 500:
            grupo_cupons.clear()
        if total < 0:
            grupo_cupons.clear()  
    move(Player)
    dt = relogio.tick(60)/1000.0
    animar(Player, dt)   
    draw(Player, tela)
    pygame.display.flip()
    

pygame.quit