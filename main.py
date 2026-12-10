import pygame
pygame.init()

#janela
largura = 800
altura = 600
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Muquirana Life")
#background
background = pygame.image.load("assets/backgrounds/fundo supermercado.png")
background = pygame.transform.scale(
    background,
    (800, 600)
)
#menu
from src.menu import desenhar_menu, controle_menu, selec_opcao
preto = (0, 0, 0)

estado = "menu"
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
#pausa
from src.pausa import desenhar_pausa, controle_pausa, selec_opcaopausa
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