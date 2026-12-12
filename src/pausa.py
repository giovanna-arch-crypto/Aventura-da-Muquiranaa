import pygame


#configs
pause = {
    "opcoes": ["CONTINUAR", "MENU INICIAL", "REINICIAR", "SAIR"],
    "selecionado": 0
}


#cores
preto = (0, 0, 0)
vermelho = (180, 30, 30)
amarelo_menu = (255, 255, 122)


#fonte
fonte = pygame.font.Font(None, 50)


#desenhar a pausa
def desenhar_pausa(tela):
    tela.fill(amarelo_menu)
    for i, opcao in enumerate(pause["opcoes"]):
        if i == pause["selecionado"]:
            cor = vermelho
        else:
            cor = preto
        texto = fonte.render(opcao, True, cor)
        pos_x = 250
        pos_y = 200 + (i*70)
        tela.blit(texto, (pos_x, pos_y))
#controles sa pausa
def controle_pausa(evento):
    if evento.type == pygame.KEYDOWN:
        if evento.key == pygame.K_UP:
            pause["selecionado"] -= 1
        if evento.key == pygame.K_DOWN:
            pause["selecionado"] += 1
        pause["selecionado"] %= len(pause["opcoes"])
#execução
def selec_opcaopausa():
    selecionado = pause["selecionado"]
    if selecionado == 0:
        return "continuar"
    elif selecionado == 1:
        return "menu"
    elif selecionado == 2:
        return "reiniciar"
    elif selecionado == 3:
        return "sair"