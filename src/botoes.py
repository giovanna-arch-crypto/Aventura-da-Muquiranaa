import pygame
start_botao = {
    "texto": "START",
    "rect": pygame.Rect(280, 280, 240, 50),
    "cor": (100, 20, 20),
    "cor_texto": (255, 255, 255)
}
opcoes_botao = {
    "texto": "OPÇÕES", 
    "rect": pygame.Rect(280, 350, 240, 50),
    "cor": (100, 20, 20),
    "cor_texto": (255, 255, 255)
}
botao_quit = {
    "texto": "SAIR",
    "rect": pygame.Rect(280, 420, 240, 50),
    "cor": (100, 20, 20),
    "cor_texto": (255, 255, 255)
}
#desenhar o botão
def draw_botao (tela, botao):
    pygame.draw.rect (
        tela,
        botao["cor"]
        )
        #fonte
        fonte = pygame.font.Font(None, 35)
        #texto
        texto = fonte.render(
            botao["texto"],
            True,
            botao["cor_texto"],
        )
        texto_rect = texto.get_rect(
            center = botao["rect"].center
        )
        #centraliza o texto
        texto_rect = texto.get_rect(
            center = botao["rect"].center
        )
        tela.blit(texto, texto_rect)
#verifica os cliques
def clique_botao(botao, mouse):
    return botao["rect"].collidepoint(mouse)