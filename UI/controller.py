import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        # TODO
        # 1. Converte l'input in float: se è vuoto o non è un numero, float() solleva ValueError
        try:
            soglia = float(self._view.importo_medio_minimo.value)
        except ValueError:
            self._view.show_alert("Inserire un valore numerico valido!")
            return

        # 2. Costruisce il grafo nel Model
        self._model.costruisci_grafo(soglia)

        # 3. Pulisce e popola la ListView
        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Filiali: {self._model.get_num_nodes()}")
        )
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero di Collegamenti: {self._model.get_num_edges()}")
        )

        for idx, (f1, f2, attr) in enumerate(self._model.get_all_edges(), start=1):
            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"{idx}) [{f1} -> {f2}] -- Importo medio per bonifico: € {attr['weight']:.2f}")
            )

        self._view.update()
