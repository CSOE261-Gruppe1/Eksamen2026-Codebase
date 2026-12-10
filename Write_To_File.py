#impotere Path from standart biblioteket pathlib
from pathlib import Path

def Safe_search(Search_History):
    '''
    Bruger Search_History nested dict til at skrive på en pæn
    opbygget måde til en .log fil
    '''
    program_folder = Path.cwd()
    #Åbner eller laver en log fil med overwrite funktionen
    with open(program_folder / "Searches.log", "a") as Searches:
        #første for loop tager hvad brugeren har søgt på
        for search_term in Search_History:
            #skriver et ind og laver ne ny linje bag efter
            Searches.write(f"\nSearch term: {search_term}\n")
            #tager alle uniqe keys i den nested tabel
            for unique_key in Search_History[search_term]:
                #skriver den uniqe key til log filen
                Searches.write(f"ID: {unique_key}\n")
                #bruger log filen til at skrive resten af log linjen ind i log filen
                Searches.write(f"Results: {Search_History[search_term][unique_key]}\n")
            #skriver en adskillelses linje i mellem vær bruger søgs query
            Searches.write("=========================\n")