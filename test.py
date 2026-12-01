from database.dao import DAO
from model.model import Model

lista_filiali= DAO.get_all_filiali()
for filiale in lista_filiali:
    print(filiale)

print(len(lista_filiali))

mymodel=Model()
dizionario_filiali=mymodel.costruisci_dizionario_filiali()
lista_collegamenti=DAO.get_all_collegamenti(dizionario_filiali)
for collegamento in lista_collegamenti:
    print(collegamento)

