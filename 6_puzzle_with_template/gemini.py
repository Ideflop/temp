import requests

# Configuration
URL = "http://127.0.0.1:5000/puzzle"
NOMBRE_DE_PIECES = 100
TAILLE_GRILLE = 10 # Coordonnées de 1 à 10

# Résultats attendus
coordonnees_piece_71 = (None, None)
message_felicitations = None

print(f"🧩 Début de la résolution du puzzle ({NOMBRE_DE_PIECES} pièces sur une grille {TAILLE_GRILLE}x{TAILLE_GRILLE})...")

# Parcourir les pièces de 1 à 100
for piece_number in range(1, NOMBRE_DE_PIECES + 1):
    
    # Parcourir les coordonnées (x, y) de (1, 1) à (10, 10)
    for x in range(1, TAILLE_GRILLE + 1):
        for y in range(1, TAILLE_GRILLE + 1):
            
            # Préparer le corps de la requête JSON
            payload = {
                "piece": piece_number,
                "x_abscissa": x,
                "y_ordinate": y
            }
            
            try:
                # Effectuer la requête POST
                response = requests.post(URL, json=payload)
                
                # Vérifier le statut de la réponse
                status_code = response.status_code
                
                if status_code == 201:
                    # Pièce placée correctement (mais pas la dernière)
                    print(f"✅ Pièce {piece_number} placée à ({x}, {y})")
                    
                    # Enregistrer les coordonnées de la pièce 71 si c'est la bonne
                    if piece_number == 71:
                        coordonnees_piece_71 = (x, y)
                        
                    # Passer à la pièce suivante
                    break 
                    
                elif status_code == 200:
                    # Dernière pièce placée, puzzle terminé
                    message_felicitations = response.text
                    print(f"🎉 Pièce {piece_number} placée à ({x}, {y}). Puzzle terminé!")
                    
                    # Enregistrer les coordonnées de la pièce 71 si c'est la bonne
                    if piece_number == 71:
                        coordonnees_piece_71 = (x, y)
                        
                    # Arrêter toutes les boucles
                    raise StopIteration 
                    
                elif status_code == 202:
                    # Mauvaise place, continuer avec les autres coordonnées (y)
                    continue 
                
                else:
                    # Gérer les autres codes d'erreur
                    print(f"⚠️ Erreur inattendue pour la pièce {piece_number} à ({x}, {y}): Code {status_code}")
                    
            except requests.exceptions.RequestException as e:
                print(f"❌ Erreur de connexion au serveur pour la pièce {piece_number}: {e}")
                # En cas d'erreur de connexion, on peut choisir de s'arrêter
                raise
        
        # Si la pièce a été placée (statut 201 ou 200), on sort aussi de la boucle x
        if response.status_code in [201, 200]:
            break

    # Si le puzzle est terminé (statut 200), on sort de la boucle piece_number
    if message_felicitations is not None:
        break

print("\n--- Résultats ---")
print(f"**Coordonnées (x, y) de la pièce 71** : {coordonnees_piece_71}")
print(f"**Message de félicitation final** :\n{message_felicitations}")
