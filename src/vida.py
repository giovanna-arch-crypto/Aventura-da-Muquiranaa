def Sistema_Vida(dano, vida):
    situação = True
    if dano == True:
        vida -= 1
        if vida == 0:
            situação = False
            print("Game Over")
        else:
            situação = True
            return vida