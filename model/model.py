from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self._dizionario_filiali = {}
        self.G = nx.Graph()

        self._carica_dati()

    def costruisci_dizionario_filiali(self):
        lista_filiali = DAO.get_all_filiali()
        for filiale in lista_filiali:
            self._dizionario_filiali[filiale.id] = filiale
        return self._dizionario_filiali

    def _carica_dati(self):
        """
            Popola in memoria sia la mappa {id: Filiale} sia la lista completa
            di tutti i Collegamento dal DAO, evitando nuove query ad ogni click.
            """
        self.costruisci_dizionario_filiali()
        # Le filiali (i nodi) sono tutti i valori del dizionario costruito sopra
        self._nodes = list(self._dizionario_filiali.values())
        # Passa il dizionario al DAO per ottenere la lista di oggetti Collegamento
        self._edges = DAO.get_all_collegamenti(self._dizionario_filiali)

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO
        #Svuota il grafo precedente prima di ricostruirlo con la nuova soglia
        self.G.clear()
        #Aggiungo i nodi
        self.G.add_nodes_from(self._nodes)
        #Aggiungo solo i collegamenti
        for c in self._edges:
            if c.importo_medio >= threshold:
                self.G.add_edge(c.f1, c.f2, weight=c.importo_medio)

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        # TODO
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        # TODO
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        # TODO
        return list(self.G.edges(data=True))
