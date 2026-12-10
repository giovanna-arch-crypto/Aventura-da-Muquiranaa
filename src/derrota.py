derrota = {
    "texto": "GAME OVER! Aperte R para tentar novamente!"
}
import pygame
#cores
preto = (0, 0, 0)
branco = (255, 255, 255)


#fonte
fonte = pygame.font.Font(None, 35)


#desenhar tela de derrota
def desenhar_derrota(tela):
    tela.fill(preto)
    texto = fonte.render(derrota["texto"], True, branco)
    pos_x = 150
    pos_y = 200
    tela.blit(texto, (pos_x, pos_y))

