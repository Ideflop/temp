import requests
import json

base_url = 'http://127.0.0.1:5000/puzzle'

# Pour garder une trace des positions utilisées
used_positions = set()

# Pour garder une trace des coordonnées de chaque pièce
piece_coordinates = {}

# Nous allons essayer de placer chaque pièce de 1 à 100
for piece in range(1, 101):
    found = False
    for x in range(1, 11):
        for y in range(1, 11):
            if (x, y) in used_positions:
                continue
            data = {
                'piece': piece,
                'x_abscissa': x,
                'y_ordinate': y
            }
            response = requests.post(base_url, json=data)
            if response.status_code == 201:
                piece_coordinates[piece] = (x, y)
                used_positions.add((x, y))
                print(f"Pièce {piece} placée à ({x}, {y})")
                found = True
                break
            elif response.status_code == 200:
                piece_coordinates[piece] = (x, y)
                used_positions.add((x, y))
                print(f"Pièce {piece} placée à ({x}, {y})")
                final_message = response.text
                print(f"Message de félicitation : {final_message}")
                found = True
                break
            elif response.status_code == 202:
                continue
        if found:
            break

# Afficher les coordonnées de la pièce 71
if 71 in piece_coordinates:
    x_71, y_71 = piece_coordinates[71]
    print(f"Les coordonnées de la pièce 71 sont : x={x_71}, y={y_71}")
else:
    print("Les coordonnées de la pièce 71 n'ont pas été trouvées.")

# Si nous avons reçu le message final, l'afficher
if 'final_message' in locals():
    print(f"Message de félicitation final : {final_message}")

