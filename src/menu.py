import pygame

#configurações
menu = {
    "opcoes": ["JOGAR", "SAIR"],
    "selecionado": 0,
    "ativo": True
}

#cores
preto = (0, 0, 0)
vermelho = (180, 30, 30)
amarelo_menu = (255, 255, 122)

#fonte
fonte = pygame.font.Font(None, 50)

#desenhar o menu
def desenhar_menu(tela):
    tela.fill(amarelo_menu)
    for i, opcao in enumerate(menu["opcoes"]):
        if i == menu["selecionado"]:
            cor = vermelho
        else:
            cor = preto
        texto = fonte.render(opcao, True, cor)
        pos_x = 300
        pos_y = 200 + (i*70)
        tela.blit(texto, (pos_x, pos_y))
#controles do menu
def controle_menu(evento):
    if evento.type == pygame.KEYDOWN:
        if evento.key == pygame.K_UP:
            menu["selecionado"] -= 1
        if evento.key == pygame.K_DOWN:
            menu["selecionado"] += 1
        menu["selecionado"] %= len(menu["opcoes"])
#execução
def selec_opcao():
    selecionado = menu["selecionado"]
    if selecionado == 0:
        return "jogar"
    elif selecionado == 1:
        return "sair"