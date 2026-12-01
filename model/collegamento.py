from dataclasses import dataclass

from model.filiale import Filiale


@dataclass
class Collegamento:
    f1:Filiale
    f2:Filiale
    importo_medio: float

    #Per la stampa mi riferisco alla stampa voluta nell'interfaccia finale(e alla stampa della filiale)
    def __str__(self):
        return f"[{self.f1} -> {self.f2}] -- Importo medio per bonifico: € {self.importo_medio:.2f}"

    def __hash__(self):
        return hash(frozenset({self.f1, self.f2}))

