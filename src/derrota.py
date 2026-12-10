derrota = {
    "texto": "GAME OVER! Aperte R para tentar novamente!"
}
#cor fundo
preto = (0, 0, 0)
branco = (255, 255, 255)
#fonte
fonte = pygame.font.Font(None, 50)
#desenhar tela de derrota
def desenhar_derrota(tela):
    tela.fill(preto)
    texto = fonte.render(opcao, True, branco)
    pos_x = 300
    pos_y = 200 + (i*70)
    tela.blit(derrota["texto"], (pos_x, pos_y))