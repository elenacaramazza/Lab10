from database.DB_connect import DBConnect
from model.collegamento import Collegamento
from model.filiale import Filiale


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_all_filiali():
        conn = DBConnect.get_connection()
        if conn is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor=conn.cursor(dictionary=True)
        query="SELECT * FROM filiale"

        result=[]
        try:
            cursor.execute(query)
            for row in cursor:
                result.append(Filiale(**row))
        except Exception as e:
            print(f"Errore durante l'esecuzione della query get_all_filiali: {e}")
        finally:
            cursor.close()
            conn.close()

        return result

    @staticmethod
    def get_all_collegamenti(dizionario_filiali):
        conn = DBConnect.get_connection()
        if conn is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = conn.cursor(dictionary=True)
        query = """SELECT LEAST(id_filiale_origine ,id_filiale_destinazione ) AS f1,
		                GREATEST(id_filiale_origine ,id_filiale_destinazione) AS f2,
		                AVG(importo) AS importo_medio
                    FROM bonifico
                    WHERE id_filiale_origine <> id_filiale_destinazione 
                    GROUP BY f1,f2"""

        result=[]
        try:
            cursor.execute(query)
            for row in cursor:
                id1=row["f1"]
                id2=row["f2"]
                if id1 in dizionario_filiali and id2 in dizionario_filiali:
                    collegamento = Collegamento(
                        f1=dizionario_filiali[id1],
                        f2=dizionario_filiali[id2],
                        importo_medio=float(row["importo_medio"])
                    )
                    result.append(collegamento)
        except Exception as e:
            print(f"Errore durante l'esecuzione della query get_all_filiali: {e}")
        finally:
            cursor.close()
            conn.close()

        return result