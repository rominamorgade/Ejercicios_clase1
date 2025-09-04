#Dado dos conjuntos A y B , escribe un programa de Python que imprima los elementos que se encuentran en A y en B.
hermetica = {"ricardo", "oconnor", "romano", "claudio"}
malon = {"oconnor", "karlos", "romano", "javier"}

bandas = hermetica & malon
print("Los elementos que que se encuentran en ambos conjuntos son :", bandas)