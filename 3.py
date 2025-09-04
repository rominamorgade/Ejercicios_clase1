#Dado dos conjuntos, A y B, escribe un programa en Python que imprima el conjunto de los elementos que se encuentran en A o B, pero No en ambos.
flores = {"rosa", "clavel", "tulipan", "lirio"}
flores2 = {"margarita", "rosa", "orquidea"}
print("El conjunto de los elementos que se encuentran en A o B, pero No en ambos, son:", flores.symmetric_difference(flores2))