# UWB TWR (provenant d’EBYTE) : plan construction programmation

## Fonctionnement Global

Partons sur un constat clair :
- **Anchor** est situé sur le système principal (**Robot-Poubelle**).
- **Target** (cible, objectif) est situé sur la **station**.

1. L’utilisateur enclenchera (via un bouton poussoir) le démarrage de la recherche, ce qui réveillera le module UWB **Anchor**.
2. Via `uwb.py`, l’Anchor enverra une requête pour obtenir la distance qui sépare l’Anchor du Target. Normalement, le module Anchor découpera et mettra en forme les données reçues sous forme de trame, puis enverra via le port UART (TX) au **N16R8** l’identifiant (ID/Adresse) du module concerné ainsi que la distance mesurée (en centimètres ou millimètres).
3. L’enregistrement de cette valeur (distance) se fera sous forme de dictionnaire Python, et `main.py` (ou la boucle principale) l’enverra automatiquement vers `navigation.py`.

Ainsi, après récupération de la distance, `navigation.py` travaillera : il vérifiera ses alentours (via ses capteurs ultrasons) et choisira aléatoirement un « port » (une direction) non occupé (par exemple, si le sud est bloqué et qu’il ne reste que le nord et l’ouest, il fera un tirage aléatoire entre les deux).

## Fonctionnement (avancé)

Comment le système (le module UWB) récupère-t-il cette valeur ? Bonne question :

1. L’Anchor envoie une requête radio UWB au Target.
2. L’Anchor reçoit la réponse du Target, mesure le temps aller-retour du signal UWB, puis en déduit la distance.

`requête => réponse => calcul du temps de vol = distance`

$$\text{Temps de trajet} = \frac{(t_2 - t_1) - \text{Temps de traitement de la station}}{2}$$

$$\text{Distance} = \text{Temps de trajet} \times c$$

> [!NOTE]
> "$c$" correspond à la vitesse de la lumière, soit $3 \times 10^5\text{ km/s}$ (ou $3 \times 10^8\text{ m/s}$).