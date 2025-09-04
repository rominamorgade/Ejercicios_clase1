#Dado dos conjuntos, A y B, escribe un programa en Python que imprima los elementos que se encuentran en A o en B, o en ambos.
grupo = {"gabo","sergio","ale"}
grupo2 = {"caro","jesi","romi","gabo"}

grupo3 = grupo | grupo2
print("Los elementos que se encuentran en 'grupo' o en 'grupo2', o en ambos son:", grupo3)