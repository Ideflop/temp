#!/usr/bin/env python3
"""
solve_puzzle.py

Brute-force solver for the puzzle_with_template Flask server.

- First finds coordinates of piece 71.
- Then places every piece in turn (brute forcing x,y) until server returns 200,
  at which point it prints the final congratulation message.

Usage:
    python3 solve_puzzle.py

Requirements:
    pip install requests
"""

import requests
import time
import sys
from itertools import product

BASE_URL = "http://127.0.0.1:5000"
PUZZLE_ENDPOINT = "/puzzle"
MAX_X = 10
MAX_Y = 10
PIECE_TO_FIND = 71  # pièce dont on veut d'abord trouver la coordonnée

TIMEOUT = 5.0  # seconds per request
DELAY = 0.02   # petit délai entre requêtes pour ne pas inonder le serveur

session = requests.Session()

def post_piece(piece, x, y):
    url = BASE_URL + PUZZLE_ENDPOINT
    payload = {"piece": piece, "x_abscissa": x, "y_ordinate": y}
    try:
        r = session.post(url, json=payload, timeout=TIMEOUT)
    except requests.RequestException as e:
        print(f"[ERROR] requête pour pièce {piece} ({x},{y}) a échoué: {e}")
        return None, None
    return r.status_code, r.text

def find_piece_coords(piece):
    print(f"[*] Recherche des coordonnées de la pièce {piece}...")
    for x, y in product(range(1, MAX_X+1), range(1, MAX_Y+1)):
        status, text = post_piece(piece, x, y)
        if status is None:
            # erreur réseau : on attend un peu et on réessaye cette position
            time.sleep(0.5)
            continue
        # 201 : pièce bien placée (mais puzzle non terminé)
        # 200 : puzzle terminé (peu probable pour une seule pièce, mais géré)
        if status == 201 or status == 200:
            print(f"[OK] Pièce {piece} placée en ({x}, {y}) -> status {status}")
            return (x, y, status, text)
        # 202 : mauvaise place, continuer
        # autres codes : afficher pour debug puis continuer
        if status not in (202,):
            print(f"[INFO] statut inattendu {status} pour pièce {piece} ({x},{y}) ; réponse: {text}")
        time.sleep(DELAY)
    print(f"[!] Coordonnées pour la pièce {piece} non trouvées (toutes les positions essayées).")
    return None

def solve_full_puzzle(start_piece=1, total_pieces=100):
    """
    Résout le puzzle en testant chaque pièce de start_piece..total_pieces.
    Retourne le message final si obtenu (status 200).
    """
    placed_coords = {}  # (x,y) -> piece
    placed_pieces = set()

    # Optionnel: si on a déjà trouvé la pièce 71, on peut pré-remplir placed_coords/pieces.
    # Mais ce script va d'abord chercher pièce 71 séparément et l'ajouter ensuite.

    for piece in range(start_piece, total_pieces+1):
        if piece in placed_pieces:
            continue

        found = False
        for x, y in product(range(1, MAX_X+1), range(1, MAX_Y+1)):
            if (x, y) in placed_coords:
                # si une coordonnée est déjà prise, le serveur devrait la refuser ; on peut l'ignorer pour accélérer
                continue
            status, text = post_piece(piece, x, y)
            if status is None:
                time.sleep(0.5)
                continue
            if status == 201:
                placed_coords[(x, y)] = piece
                placed_pieces.add(piece)
                print(f"[PLACED] Pièce {piece} -> ({x},{y}) ; status=201")
                found = True
                break
            elif status == 200:
                # dernière pièce placée, on a le message final
                print(f"[DONE] Pièce {piece} placée en ({x},{y}) ; status=200")
                print("=== Message final du serveur ===")
                print(text)
                print("================================")
                return text
            else:
                # 202 ou autre : continuer
                pass
            time.sleep(DELAY)
        if not found:
            print(f"[WARN] Pièce {piece} : pas trouvée (toutes positions testées ou erreurs).")
            # Ne s'arrête pas : on continue, peut-être la pièce sera trouvée plus tard
            # (selon implémentation serveur ceci peut indiquer un problème)
    print("[INFO] Boucle terminée sans obtenir de status 200.")
    return None

def main():
    # 1) trouver la position de la pièce 71
    #res = find_piece_coords(PIECE_TO_FIND)
    #if not res:
    #    print("[ERROR] Impossible de trouver la pièce 71 automatiquement.")
    #    sys.exit(1)
    #x71, y71, status71, text71 = res
    #print(f"Coordonnées trouvées pour la pièce {PIECE_TO_FIND} : x={x71}, y={y71}, status={status71}")
    #if status71 == 200:
    #    print("Le serveur a retourné 200 en plaçant la pièce 71 (puzzle terminé).")
    #    print("Message final :")
    #    print(text71)
    #    return

    # 2) Maintenant résoudre tout le puzzle pour obtenir le message final.
    # Nous voulons s'assurer que la pièce 71 est prise en compte comme placée.
    # Si status71 == 201, la pièce 71 est déjà marquée comme placée.
    print("[*] Démarrage de la résolution complète du puzzle (brute force).")
    final_msg = solve_full_puzzle(start_piece=1, total_pieces=100)
    if final_msg:
        print("[SUCCESS] Message final reçu :")
        print(final_msg)
    else:
        print("[FAILED] Aucun message final (200) reçu. Vérifiez le serveur et relancez le script.")

if __name__ == "__main__":
    main()

