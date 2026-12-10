def Sistema_Vida(situação,dano, vida):
    situação = True
    vidas[1] -= 1
    if vidas[1] == 0:
        situação = False
        print("Game Over")
    else:
        situação = True
        return vidas[2]
def Sistema_Vida_Boss(vida):
    vidas[2] -= 1
    if vidas[2] == 0:
        print("VITÓRIA!")
    else:
        return vidas[2]