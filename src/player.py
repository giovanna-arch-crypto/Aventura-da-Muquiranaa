import pygame
Player = {
    #posições
    "x" : 300,
    "y" : 450,
    #dimensões
    "largura": 32,
    "altura": 48,
    #velocidade
    "velocidade": 6.6,
    #cor
    "cor" : (255, 217, 0),
}
    #retangulo
Player["rect"] = pygame.Rect(
    Player["x"],
    Player["y"],
    Player["largura"],
    Player["altura"],
    )

        #movimentação
def move(p):
        #movimentação A D
        teclas = pygame.key.get_pressed()
        if teclas [pygame.K_d]:
            p["rect"].x += p["velocidade"]
        if teclas [pygame.K_a]:
            p["rect"].x -= p["velocidade"]
        #bordas
        if p["rect"].left < 0:
            p["rect"].left = 0
        if p["rect"].right > 550:
            p["rect"].right = 550
        if p["rect"].top < 0:
            p["rect"].top = 0
        if p["rect"].bottom > 750:
            p["rect"].bottom = 750
    #desenha o personagem na tela
def draw(p, tela):
        pygame.draw.rect(tela, p["cor"], p["rect"])