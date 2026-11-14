# Guide pour le Dashboard

Vous rencontrer des problèmes ? Juste curieux? Ou même découvrir comment fonctionne le dashboard?

> [!NOTE]
> L'appelation "Dashboard" et "Logiciel" ou même "Software" est identique.

# FAQ

Q : J'obtiens un "Unexpected network error: HTTPS..."

R : Vérifier votre connexion Internet, le logiciel essaye de vérifier l'accès au dépot Github. 

Q : Lorsque j'ouvre `TA.exe`, le cmd (le terminal) s'ouvre également accompagné.

R : C'est TOTALEMENT normal ! Ils sont complémentaires (et en couple aussi, bientôt le mariage). Pour me facilitez le travail, certaines informations sont proposée nativement au terminal.

# Fonctionnement : 

-- Appuie sur "Upload the code" ("Téléverse le code") : 

1. Le software vérifie si l'accès au dépot Github est valide.
2. Si oui, il télécharge à la dernière version (commit) le dossier "Firmware".
3. Stocke ce dossier à %APPDATA% et l'injecte sur l'ESP32.

-- Comment les data de Robot-Poubelle sont transmise sur l'ordinateur ?

Robot-Poubelle utilise la technologies BLE 