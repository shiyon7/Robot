# Robot Arduino + Python

Allume une led verte si un obstacle se trouve devant le capteur

## Communication
- Liaison série USB, 9600 bauds
- Un message = une ligne de texte terminée par \n
- Format : COMMANDE
- Lancement : python main.py "Port"

## Python -> Arduino (ordres)
- type : commande :actions
- rouge : allume la led rouge
- vert allume la led verte

## Arduino -> Python (informations)
- type: message :signification
- dist : distance donné par le capteur
