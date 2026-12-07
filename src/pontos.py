#5 cupons, 3 cupons de ganhar e 2 de perder. Cada cupom é um def, e no final faz um vetor com todos os cupons dentro
a = 10
b = 25
c = 50
def cupom10(a, total):
    #colocar a fisica do cupom e tal, mas acho que dá pra usar um def nisso, sla
    total += a
    return total
def cupom25(b,total):
    total += b
    return total
def cupom50(c, total):
    total += c
    return total
def cupom50n(c,total):
    total -= c
    return total
def cupom10n(a,total):
    total -= a
    return total
cupons = [cupom10,cupom25,cupom50,cupom10n,cupom50n]