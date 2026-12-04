#impotere Path from standart biblioteket pathlib
from pathlib import Path

def Safe_search(Search_History):
    program_folder = Path.cwd()
    print(program_folder)
    with open(program_folder / "Searches.log", "a") as Searches:
        for search_term in Search_History:
            Searches.write(f"\nSearch term: {search_term}\n")
            for unique_key in Search_History[search_term]:
                Searches.write(f"ID: {unique_key}\n")
                Searches.write(f"Results: {Search_History[search_term][unique_key]}\n")
                Searches.write("-------------------------\n")