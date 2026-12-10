import pygame
style_sheet = pygame.image.load("Mulquirana-life/assets/backgrounds/style_sheet_mulkirana_limpo.png").convert_alpha()

LARG_frame = style_sheet.get_width() // 8
ALT_frame = style_sheet.get_height() // 3     

def carregar_frames (linha, quantd):
    frames = []
    for coluna in range (quantd):
        x = coluna * LARG_frame
        y = linha * ALT_frame

        frame = style_sheet.subsurface(
           (x, y, LARG_frame, ALT_frame)
)

        frame = pygame.transform.scale(frame,(120, 146))
        frames.append(frame)
    return frames

#animações da mulkirana/player
parado = carregar_frames (0, 1)
correndo_direita = carregar_frames(1, 1)
correndo_esquerda = carregar_frames (2, 1)

Player = {
    #posições
    "x" : 300,
    "y" : 400,
    #dimensões
    "largura": 120,
    "altura": 146,
    #velocidade
    "velocidade": 6.6,
    #cor
    "cor" : (255, 217, 0),
    "animacoes": {
        "parado" : parado,
        "correndo_direita" : correndo_direita,
        "correndo_esquerda" : correndo_esquerda,
    },

    "acao" : "parado",
    "frame_atual": 0, 
    "tempo_animacao" : 0,
    "rect" : pygame.Rect(300, 400, 60, 76)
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
            p["rect"].right = 500
        if p["rect"].top < 0:
            p["rect"].top = 0
        if p["rect"].bottom > 600:
            p["rect"].bottom = 600
        if teclas [pygame.K_d]:
            Player["acao"] = "correndo_direita"
        elif teclas [pygame.K_a]:
            Player ["acao"] = "correndo_esquerda"
        else:
            Player["acao"] = "parado"

def animar (Player, dt):
    frames = Player["animacoes"][Player["acao"]]    
    Player["frame_atual"] = 0
    
    #desenha o personagem na tela
def draw(Player, tela):
    frames = Player["animacoes"] [Player["acao"]]
    imagem = frames[Player["frame_atual"]]
    tela.blit(imagem, Player["rect"])