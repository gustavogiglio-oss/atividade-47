#conjunto 

conjuntoa= {1, 2, 3, 4,}
conjuntob = {3, 4, 5, 6}

#uniao
uniao = conjuntoa | conjuntob
print(uniao)

#interseccao(elemeentos em comum)
inter = conjuntoa & conjuntob
print(inter)

#diferenca
dif = conjuntob - conjuntoa
print(dif)

#diferenca simetrica (elementos que estão em um ou outro conjunto, mas não em ambos)
dif_sim = conjuntoa ^ conjuntob
print(dif_sim)

