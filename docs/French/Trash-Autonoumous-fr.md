# Robot-Poubelle | Documentation : 

> [!Note]
> ⚠️ Projet en cours de développement. La documentation est susceptible de changer.

Ce document vise à vous guider pour reproduire Robot-Poubelle, il apporte du contexte et le déroulement chronologique du projet. 

> [!Note]
> Status du projet : Dévelopement actif

> [!Note]
> Projet inspiré à l'origine par les travaux de HTX Studio.


Une petite poubelle robot (pour habitation) intelligente capable d’aller à un point A jusqu’à un point B en toute autonomie, l’utilisateur du produit aura une télécommande/station pour exécuter les commandes/instructions à distance. Elle sera en forme d’un petit cylindre. 

Ayant un habitacle dans la cuve, non visible pour y ranger les composants et le matériel nécessaire.

Ceci est mon premier projet en électronique et robotique.

# Théorie :

- 3 roulettes (dont 1 folles et 2 motorisés, un entraînement différentiel)
- Boîtier
- Moteur
- Batterie type industriel
- ESP32 N16R8
- Capteurs ultrasons (pour éviter les obstacles telles que des murs)

Maintenant, j’ai plusieurs manières pour faire venir le robot vers moi/station :

1. Wake-Word, il se balade dans toute l’habitation et lorsqu'il entend un mot tel que (Viens!) « poubelle vient ici » il se met à se rapprocher de la personne.
2. Un tag que l’utilisateur garde et ainsi le robot se dirigera vers la station.
3. Via un site web/logiciel.
4. Via une télécommande.

J’opte pour la dernière option, «via une télécommande». La principale difficulté est la “connaissance” de l'environnement depuis le robot, car, comment faire comprendre au robot, la localisation exacte de l’utilisateur ? Car d’ici là, naît un compromis entre coûts, précision et latence, qui sont les principaux défi  des concepteurs de solutions de localisation indoor. 

Plus tu veux de précision sans infrastructure, plus il faut de calcul embarqué (donc de batterie, de chaleur, et de prix). Et j'essaie de ne pas dépasser 500 euro.

Ainsi, je choisis la technologie UWB pour la «connaissance» de l’environnement, néanmoins, il existe plusieurs type d’UWB : 

- UWB / TOA/ToF (Time of Arrival / Time of Flight) : On mesure le temps que met le signal radio pour parcourir la distance entre les 2 modules. Comme la vitesse des ondes radio est connue (vitesse de la lumière), on en déduit la distance, (distance = temps de vol x vitesse de la lumière). 

**AVANTAGES  :** Précision de l’ordre de 10-30 cm avec l’UWB (grâce à la largeur des bandes très large du signal, cela permet une mesure temporelle très fine).
**LIMITE :** Nécessite une synchronisation d’horloges extrêmement précise entre les 2 modules (au niveau de la nanoseconde), ce qui est très complexe seul.

- TWR (Two-Way Ranging) : Une variante pratique du ToF qui évite le problème de synchronisation d'horloge. Le module A envoie un signal, le module B répond, et A mesure le temps aller-retour total. En connaissant (ou en estimant) le délai de traitement de B, on calcule la distance réelle. 
Avantage : C'est la méthode la plus utilisée en pratique avec les puces comme le DWM3000, car elle ne nécessite pas d'horloges synchronisées entre les deux appareils — chaque module utilise sa propre horloge locale. 
Résultat : Donne uniquement la distance (pas la direction).

Je choisis la technique de l’UWB TWR, avec uniquement 2 modules (car le coût est assez élevé, 23 euro pour le DWM1000 et 43 euro pour le DWM 3000). Je ferai de la MVP thinking (start small, iterate) littéralement, je testerai pendant quelques semaines si 2 modules UWB TWR suffisent et si le robot-poubelle n’est pas en difficulté, si oui, alors j’achèterai un 3e module et un esp32 (et une batterie et un bouton, j’y en reviendrai plus tard).

> [!NOTE]
> PS : Si vous souhaitez, connaître plus à propos de l’uwb, suivez https://tecnoloblog.com/fr/technologie-UWB-ultra-large-bande/ (aucun lien affilié, t’inquiète pas).

> Notez que le nombre de module uwb influence directement la puissance et intelligence du système (dans notre cas, le système est le robot-poubelle). Donc, oui, pour de la localisation indoor (intérieur), l’UWB est une excellente solution ! 

Pour avoir une meilleur connaissance, voici un récapitulatif : 

###  UWB : Avantages et Limitations

| Avantages | Limitations |
| :--- | :--- |
| **Précision de localisation :** Marge d'erreur < 10 cm (bien meilleure que le Bluetooth). | **Couverture limitée :** Portée restreinte à quelques mètres seulement. |
| **Vitesse de transmission :** Débit jusqu'à 27 Mbit/s (mobile) et 1.6 Gbit/s (courte distance). | **Interopérabilité :** Normes encore jeunes et souvent propriétaires. |
| **Faible consommation :** Fonctionne des années sur une simple pile bouton. | **Coût de mise en œuvre :** Composants et puces encore relativement chers. |
| **Capacité de pénétration :** Traverse mieux les matériaux que les autres signaux. | **Réglementation :** Déploiement soumis aux règles de chaque pays. |
| **Santé et sécurité :** Très peu d'interférences et signaux difficiles à pirater. | **Adaptation au marché :** Technologie perçue comme "avancée" par le grand public. |

Textes à propos des limitation et avantages de l'UWB, provenant https://tecnoloblog.com/fr/technologie-UWB-ultra-large-bande/#Limitaciones_y_retos_actuales_de_la_UWB | Technoloblog. 

Le fait d’avoir 3 modules uwb twr améliore grandement la précisions, avec 3 modules, on peut faire de la triangulation. Avec seulement 2 modules, on ne peut qu'obtenir la distance, mais pas un plan précis, d’où se trouve exactement les modules; avec 2 modules nous avons uniquement la distance (imprécis pour une navigation), alors qu’avec +3 modules, nous avons une localisation complète (beaucoup plus précis). 

# Système de fixation : 

Le sac poubelle restera coincée, se fera prendre littéralement en sandwich. 

# Choix des composants : 

> [!NOTE]
> Tout le panier de l'ensemble des composants sera divulgué à la fin et également des fichiers de modélisation 3d, gratuitement.

# Roues : 

Elle sera dotées de 3 roues omnidirectionnelles, cela permet au robot de pivoter sur lui-même et de se glisser dans n'importe quelle direction sans avoir avoir à tourner son corps. 

2 roue motorisées et 1 roue folle

![Image système des 3 roues de HTX Studio](/img/wheels.png)

> Image provenant de la vidéo "We Built an Auto-aiming Trash Can" de HTX Studio. 


# Micro-Controlleur : 

J'hésitais entre un Raspberry Pi 5/4 ou un Esp32, mais, j'opte finalement pour un Esp32. Pourquoi ?? : 

- Moins de consommation électrique.
- Suffisant pour un prototype.
- Démarrage instannée (Raspberry Pi charge un noyaux Linux).
- Prix moins abusif.

Son seul point négatif est qu'il ne supporte pas Python, il lui faut du Micro-Python ou du C++. Ainsi, je vais programmer le software (logiciel) de ce projet en MicroPython, mais ensuite faire une migration en C++, lorsque j'aurai acquis une bonne connaisance en C++. Pour déjà, améliorer le temps de traitement (C++ est plus rapide que Python1)

Attention, nuance ! l'ESP32 n'est pas parfait, mais il convient pour ce projet, par exemple si vous souhaitez faire des algorithme de navigation plus lourd, ajouter une caméra, le Raspberry Pi est mieux ! 

1 = Et oui ! C++ est plus rapide que Python car C++ est un language compilé (ce qui signifie, que lorsque la rédaction de votre programme en C++, C++ tourne et exécute une partie du code en arriere-plan). Le supplément C++ offre un meilleur contrôle sur la gestion de la mémoire et des performances accrues.

# C'est quoi Micro-Python ? 

"Micro-Python est une version de Python adaptées aux microcontrolleurs, écrite en C."

Source : Wikipédia 

# Driver :

L'ESP32 ne sait pas communiquer avec un moteur, alors, il est nécessité d'implémenter un driver lorsque on souhaite utiliser un moteur (dans mon cas); ainsi, j’ai choisis le driver “TB6612FNG Motor Drive Board Module, High-Performance Ultra-L298N Self-Balancing Car Electric Drive Board”. Toutes le panier d’achats (acheté sur Aliexpress) sera disponible gratuitement à la fin du document (vers la rubrique «Informations complémentaires :»). 

Moteur : JGA25-370 Miniature Geared DC Motor With Encoder, 6V/12V/24V, Reversible Rotation, Torque up to 9 KG.CM, Encoder Geared DC Motor. Avec 170 de rpm, et sous 12v. 

# Module UWB : 

La version de UWB la plus récente est la DWM3000, mais elle est très cher (environs 43euro), cependant il faut prendre en compte, qu’il faudra acheter 2 ou 3 modules UWB (2 modules sont le minimum, obligatoire), ainsi j’ai décidé de prendre le DWM1000, qui est beaucoup moins cher (environs 23 euros). Les principaux changements entre les modules uwb DWM3000 et le DWM000 sont, un chiffrage plus important, une consommation d’électrique améliorée (plus intense/élevée chez le DW1000). Pour ce premier prototype, le DWM1000 me convient.

Update/Changement du 09 Juillet : 
J’ai trouvé une alternative moins chère, et suffisant pour mon projet; ainsi, je vous présente le : “Wireless Ranging Positioning Module UWB Module Ultra-Wideband Distance Measurement UART CH5 CH9 SMD EBYTE EWM550”, la version avec le port usb-c. Car, elle est adaptée aux makers, dont le nom est Devkit. 

![UWB-DevKit](/img/Main/uwb-devkit.png)
Provient de la fiche "Présentation" de la page Aliexpress.  

> [!NOTE]
> Ne vous inquitiez pas, ce sont des capuchons en plastique (jumpers) qui relient deux broches en elles pour configurer la carte en usine. Il suffit de retirer les capuchons pour y découvrir des broches femelle (pins). 

On ne touchera pas le port usb-c, on branchera des fils duponts aux broches centrales du module uwb (photo ci-contre). 

Tout le schéma du cablage est disponible gratuitement ! Descendez un peu

# Batterie 

J’ai longtemps réfléchi à quelle type de batterie pourrait me convenir, pour ce projet, et j’ai pris la décision de prendre des piles type classique (petite cylindrique), les 18650 2600 mAh 3.7V 10A. Ainsi, il y aura 3 piles 18650.... qui seront stocké sur un dock, on pourra le recharger en usb-c.

Voici le chemin pour la batterie : Recharge en Usb-C => Usb-C to (vers) DC (boîtier stockant/rechargeant les piles). 

J’imagine aussi, pour la v2 de ce projet, une borne de recharge automatique, où lorsque le robot sera à une batterie faible, il ira à une borne de recharge automatiquement. 

# Capteurs ultrasons : 

Je m’apprêtait à choisir le “Ultrasonic sensor HC-SR04 HCSR04 to world Ultrasonic Wave Detector Ranging Module HC SR04 HCSR04 Distance Sensor For Arduino“  (bleu) lorsque, la mention “For Arduino” m'a gêné, mais, la mentions n’est faite uniquement pour du Marketing (à l’époque, lorsque ces capteurs ultrasons se sont propagé, la reine était Arduino, toute la documentation, tuto, étaient destinées à Arduino), et aussi que le capteur est “idiot”, en réalité, il s’en fiche à quoi il est connecté. Donc, pourquoi j’ai renoncé de choisir le Ultrasonic sensor HC-SR04 :  
Le capteur fonctionne en 5V : Il a besoin d'être alimenté en 5V pour émettre ses ultrasons, et son signal de retour (la broche Echo) renvoie donc du 5V.
Le Raspberry Pi 4 fonctionne en 3.3V : Les broches GPIO du Raspberry Pi ne tolèrent pas plus de 3.3V. Si tu branches directement la broche Echo (5V) sur un GPIO, tu risques d'endommager définitivement ton Raspberry Pi.
Ainsi, en approfondissant la recherche de capteurs ultrasons, j’ai trouvé un lot de 4 capteurs (parfait !), sortant du 3.3v et pour Raspberry Pi, “RCWL-1601 Ultrasonic Ranging Sensor Module with I2C Interface 2-4.5M Distance Measurement“.

# Contexte plus appronfondi : 

Pour limiter les coûts d'impressions 3d (je n'ai pas d'imprimante 3D, [ici pour découvrir plus d'informations](#prestataires-dimprimerie-3d-abeille-3d)), j'ai décidé de segmenté Robot-Poubelle en plusieurs base, 4 base au total dont 2 (celui du bas et haut) qui sont obligatoire. Ainsi, une méthode Lego pour l'enboitement des pieces : 

![GIF-LEGO](/img/Main/RP-TA.gif)

Une base vaut 100mm.
Donc, un total de 400mm.

Une station est également présente pour lancer/exécuter la recherche et guider le robot vers la station (le robot ira vers la station); ce projet utilise la technologie UWB, ce qui permet une localisation et un positionnement plus précis, type TWR. Néanmoins, le nombre de modules UWB TWR influence directement les performances du système. Warning! Si vous souhaitez réaliser un projet similaire ou un projet utilisant la technologie UWB TWR, il faut obligatoirement 2 modules uwb !! 

![img](/img/Station/4.png)
![img](/img/Station/3.png)
![img](/img/Station/5.png)

Aussi, il y a un couvercle pour cacher le BOM (les composants) qui seront stocké au fond de la cuve, ayant un trou, pour insérer un doigt et soulever/remontez le couvercle pour accéder aux composants; et un petit repose (je ne sais pas comment cela s'appelle), pour fixer le sac poubelle, littéralement le prendre en sandwich.

![img](/img/Main/cover1.png)
![img](/img/Main/cover2.png)

# Pratique :  

# Architecture Logiciel : 

- `uwb.py` : Pour la logique/communication entre les modules uwb. 
- `btn.py` : Pour la logique du bouton de la station.
- `boot.py`: Premier script/fichier au démarrage.
- `core/driver.py` : Communication au driver. 
- `config.py` : Règlages des valeurs (exemple pour la vitesse).
- `core/` :  

Pas fini...

> [!NOTE]
> Tous ces fichiers (à part eux les plus simple, exemple config.py) proposent des commentaires (uniquement en anglais) pour facilitez la compréhension. 


> [!NOTE]
> JSON est conçu pour l'envoie/réception de données entre tierces, pour exemple : entre une application et un serveur : 
> Pour enregister votre compte sur un réseau social, l'application doit envoyer les données de votre compte sur un serveur, ainsi, JSON est devenue une référence incontournable pour l'envoie/réception de donnèes, il est rapide, léger et lisible par n'importe quelle personne. 

**# Pourquoi je n'ai pas programmé le config en .json?** C'est une très bonne question, déjà, généralement, MicroPython est plus performant que JSON, surtout pour les microcontrôleurs type ESP32, MicroPython gère mieux les ressources et la mémoire que JSON, plus efficace; quant à JSON, dont il a besoin de conversions complexe/lourde. Parser (lire/exploiter des données) du JSON est plus lourd en ressources que MicroPython.

La gestion des ressources sont très important lorsque on utilise des microcontrôleurs.

# Dashboard via PC | Status : En cours...

Pour facilitez le débogage du firmware (de ma part), j'ai mis en place un tableau de contrôle dynamique (dashboard). 

Cette interface permet de controler Robot-Poubelle depuis votre pc, consulter l'état de la batterie, 

# Fonctionnement

Pour former cette liason (récupérer les données en parallèle votre pc), vous devrez d'abord appairez RP. Connectez votre pc au 2e port usb-c de l'ESP32 (de la gauche vers la droite).

![.](/img/Main/port-usbc.png)

> [!NOTE]
> Les images du logiciel (Dashboard) arriveront bientôt.

Le logiciel Dashboard utilise la technologies BLE (Bluetooth Low Energy), permetant un envoi/réception de petite données, sans surcharger la batterie (de Robot-Poubelle). 

Le BLE repose sur un modèle client/serveur très simple, structuré autour de deux notions clés :

Le serveur (GATT Server / ESP32) : C'est lui qui possède les données (par exemple, les coordonnées UWB, l'état de la batterie ou les capteurs). Il organise ces données en Services (des tiroirs thématiques) et en Characteristics (les données précises, comme une valeur de distance).

Le client (GATT Client / Dashboard) : C'est lui qui vient se connecter au serveur pour lire, écrire ou s'abonner aux changements d'une caractéristique (via un mécanisme appelé Notifications). Dès que l'ESP32 a une nouvelle coordonnée à envoyer, il pousse la notification au PC instantanément.

Ces deux incovénients sont : 

- Pas conçu pour envoyer de gros données (vidéo, flux lourds), mais, dans notre cas, c'est largement suffisant.

- Connaisance en programmation modérer. 

[Plus d'informations, si vous êtes intéresser.](https://www.eukleed.fr/blogbluetooth-ble-le-guide-complet-des-connexions)

# Utilisation

1. Télécharger `TA-Setup.exe` depuis `/dashboard`.
2. Lancez `TA-Setup.exe` et suivez les consignes.
3. Ouvrez `TA.exe` si disponible, connectez votre pc aux 2e port usb-c de l'ESP32, et appuyez sur "Téléverser le code", patientez et suivez les consignes.
4. Voilà ! Maintenant profitez agréablement du dashboard.

> [!NOTE]
> Logiciel uniquement disponible en anglais, désolé...

# Système de mise à jour du Dashboard

Pour mettre à jour le Dashboard de Robot-Poubelle, la manière est peu élégante et intuitive. C'est très complexe, et je n'ai pas le temps pour en consacrer. 

C'est pour cela, que je vous conseille vivement, de consulter la README du dépot, et regarder la section "Dashboard version:" et de comparez votre numéro de version disponible sur l'interface et celle de la README.

# Modélisation 3d/CAO (Conception assisté par ordinateur) : 

Le 10 juillet, j’avais fini la grosse vérification de l'ensemble des composants, ainsi j’ai pu passer à la modélisation 3d du boîtier, je l’ai réalisé sur le logiciel de CAO FreeCAD. 
Voici quelques images : 

Voici l'ordre de modifications de la modélisation 3d : 
![img](img/Main/1.png)
![img](img/Main/4.png)
![img](img/Main/11.png)

Pour voir plus d'images (mais également d'obtenir gratuitement les fichiers de modélisation 3d), rendez vous sur le dossier «img» et vous aurez :

- Main : Le boîtier de la poubelle. 
- Station : Petit boîtier, obligatoire1 au bon fonctionnement de Robot-Poubelle, stockant un 2e module UWB.
- Relay : Petit boîtier, permettant d’améliorer les performances du robot, en stockant un module UWB.

Dans chaque dossier (de Main, Station), un dossier nommé «PCB» y sera présent. Mais le pcb (circuits imprimées) du Relay est identique à celui de la station. 

![img](/img/Main/20.png)
![img](/img/Main/21.png)

1 : Comme déjà mentionnées plus tôt, il est obligatoire d’avoir 2 module uwb, lorsque un projet utilise la technologie UWB TWR.

# Schéma du Cablage : 

Pour ce prototype, je ne ferai pas de PCB, ainsi toute le cablage se fera par des plaques BreadBoard et des Fils Dupont. 

Bon, je sais que je peux utiliser des Nets Labs, mais j'ai la flemme et pas le temps... 

![Schéma de cablage de Robot-Poubelle](/img/Main/PCB/Schematic_trash_autonoumous-1.png)

> [!NOTE]
> Une version en pdf de ce schéma de cablage est disponible : /img/pcb/Shematic_trash_autonoumous.pdf



# Batterie : 

Le premier acheminement est : 

Usb-C Mâle => Usb-c to DC Jack (le bloc de charge accepte uniquement du DC Jack) => le bloc stockant les piles => 12V => Câble DC-Jack 5,5 x 2,1 mm M vers DC Jack M => Module DC-DC 24V/12V vers 5V 5A => câble usb classic to usb-c => Port USB-C de l'ESP32-S3 N16R8.

Par la suite, ça sera l'ESP32 qui distribura l'énergie. 


> [!NOTE]
> L'ESP32-S3 N16R8 a une fonctionnalité assez sympa, il supporte nativement du 5V (uniquement via son port USB-C). Il convertit cette tension en 3.3V pour son fonctionnement interne. 

Un cheminement depuis le bloc de la batterie y sera dédiée. Le premier chemin, sera abaisser à 5V, pour alimenter l'ESP32 N16R8 (via sont port USB-C), le module UWB et les capteurs ultrasons/ultrasonique. L'autre chemin, sera à du 12V, et alimentera le driver, les moteurs.

![.....](/img/Main/Battery/2dc-1.png)


> [!NOTE]
> Lisez la rubrique "Tensions" (juste en-dessous) pour connaitre les raisons et les tensions supportées ou non par un composant (c'est juste facultative)

> [!WARNING]
> Je ne suis pas du tout un érudit en tensions, quelques erreurs peuvent se présenter. Je notifierai/modifier ce texte en conséquences du résulat que je j'obtiendrai. Je vous conseille de vous référer à une llm (I.A générative) ou personne érudit dans ce domaine si vous ne respectez pas les composants de base. 

# Tensions : 

- L'ESP32 consomme du 5V par son port USB-C et 3.3V par ses broches. ! Le port usb-c sera utilisé uniquement pour l'énergie/courant ! 

Ainsi, nous utiliserons un composant pour abaisser la tension du bloc batterie, qui fournit du 12V, pour l'abaisser à du 5V.

- Module UWB : Le port USB-C accepte/supporte du 5V (par la suite, il le converti en 3.3V), sur les pins/broches (que je ne vais pas utiliser), obligatoire d'envoyé une plage entre 1.8V et 3.6V. 

> [!NOTE]
> Il est conseillé de fournir du 3.3V pour garantir la puissance de sortie optimal.




- Driver : 

Pour la logique (VCC), il accepte/supporte une plage entre 2.7V et 5.5V.

Pour la puissance du moteur (VM) : Généralement jusqu'à 15V.

> [!WARNING]
> Dépassez cette valeur (15V), vous expose à des risques. 

Je vous conseille de choisir du 12V pour le moteur. 


- Module de capteurs ultrasons/ultrasonic RCWL-1601 : Supporte une plage entre 3.3V à 5.5V

- 3 piles Lithium-Ion 18650 2600mAh 3.7V 10A, fournissent au total &asymp; 11.1V | (3 * 3.7).

> [!NOTE]
> Une pile 18650 correspond à 3.7V.

Donc, le bloc de piles fournit du 12V.

# Premier chemin : 

12V => 5V => USB-C ESP32-N16R8 (alimentera) :  
- Module UWB
- 4 capteurs ultrasons 
- VCC Pin du driver

# Deuxième chemin : 

12V alimentera : 
- 2 moteurs
- Driver

DC Femelle to Dupont => pin VM et GND du Driver (transfert via les pins AO1/AO2 et BO1/BO2) => pin rouge du Moteur 

----------------------------------------------------------------------------------------------------------------------

# Voici l’intégralité du panier Aliexpress (composants) :

[Robot-Poubelle](https://www.aliexpress.com/p/wish-manage/share.html?spm=a2g0o.best.headerAcount.6.2bb6142dnas95B&_gl=1*7mwwf7*_gcl_au*OTE1OTEzNjYyLjE3ODMwMjUyNDQ.*_ga*MjEwMDM3NDc0MS4xNzgzMDI1MjU3*_ga_VED1YSGNC7*czE3ODcwNzE2OTckbzExNSRnMCR0MTc4NzA3MTY5NyRqNjAkbDAkaDA.&smbPageCode=wishlist-amp&spreadId=9D17F73AD6E3321969CEB72831C0C71B5633AE79CA16C14777869F45B6FCB9BF)

[Station](https://www.aliexpress.com/p/wish-manage/share.html?spm=a2g0o.best.headerAcount.6.2bb6142dnas95B&_gl=1*7mwwf7*_gcl_au*OTE1OTEzNjYyLjE3ODMwMjUyNDQ.*_ga*MjEwMDM3NDc0MS4xNzgzMDI1MjU3*_ga_VED1YSGNC7*czE3ODcwNzE2OTckbzExNSRnMCR0MTc4NzA3MTY5NyRqNjAkbDAkaDA.&smbPageCode=wishlist-amp&spreadId=9D17F73AD6E3321969CEB72831C0C71B93FDB7C95A10AED5ACF5663CEDF8DD53)

Optionnel : [Une batterie externe (PowerBank)](https://fr.aliexpress.com/item/1005007748555286.html?pdp_ext_f=%7B%22sku_id%22%3A%2212000059013375681%22%7D&sourceType=1&spm=a2g0o.wish-manage-home.0.0&gatewayAdapt=glo2fra) ou "Batterie externe Xiaomi 5000mAh, chargeur USB Type C, chargeur de batterie externe pour téléphone mobile intelligent".

> [!WARNING]
> # Attention 
> Attention ! Ce projet est en cours de développement, attendez vous à quelques erreurs ou manque, je n’ai rien acheté pour l’instant. 

--

> [!NOTE]
> Les liens des paniers Aliexpress sont très instable, si une erreur se présente, recharger la page plusieurs fois ou créer un compte. Pour être sûr à 100% ! Consultez `/docs/French/bom-fr.md`.


# Problématique rencontrées/reconnu : 

Durant le dévelopement de ce projet, j'ai bien-évidement rencontrées plusieurs problèmes, j'ai réussis à les surpasser (via une I.A Générative, Reddit, Discord...). Mais il y a eu un gros problème dont j'ai eu du mal à les corriger, dont : 

# FreeCAD : "Erreur" cavité/perçage sur une surface-plate :

Le modèle de Robot-Poubelle a besoin d'une cavité (et un perçage) sur la base 1 (du bas vers le haut) pour le port usb-c et pour les roues. Cependant, FreeCAD n'accepte pas l'ajout d'un trou sur une surface non-plate, FreeCAD exige impérativement que l'esquisse (Sketch) soit appuyée sur une surface parfaitement plane. 

Résolution : 

> [!NOTE]
> ⚠️ *** FreeCAD - Opération de soustraction sur surface courbe : Exemple** 
> L'ordre de sélection est primordial dans l'atelier **Part** :
> 1. Sélectionnez **d'abord** le corps principal (ex: le cylindre / la coque).
> 2. Maintenez `Ctrl` et sélectionnez **ensuite** l'outil de découpe (ex: le rectangle USB-C étendu).
> 3. Lancez l'outil de soustraction : le cylindre sera creusé proprement par la forme, peu importe la courbure de la surface !


# Informations complémentaire : 

Merci énormément, d’avoir pris le temps d’avoir lu ce document texte ! 

Pour les anglophones, j’ai légèrement modifier la traduction du nom de ce projet, Trash-Autonomous (Poubelle-Autonome) pour les anglophone et Robot-Poubelle (Robot-Trash) pour les francophone. 

> [!NOTE]
> Les liens des paniers Aliexpress sont très instable, si une erreur se présente, recharger la page plusieurs fois ou créer un compte. Pour être sûr à 100% ! Consultez `/docs/French/bom-fr.md`.


> [!WARNING]
> # Rappel 
> Attention ! Ce projet est en cours de développement, attendez vous à quelques erreurs ou manque, je n’ai rien acheté pour l’instant. 

# Mesures : 

Robot-Poubelle :

100mm de hauteur pour une base.
120mm de rayon pour une base. 

J'ai testé plusieurs prestataires d'imprimante 3d, mais Abeille 3d reste le moins chère. 

Les prix sont vraiment abusée chez les prestataires d'imprimerie 3d... pour les prestataires de services d’imprimerie 3d, ils ajoutent souvent une grosse marge, ainsi, imprimer en 3d chez vous ou chez un Fablab revient généralement moins cher.  

**Statut actuel :**  En cours de planification / En attente de production.

Merci infiniment à @wc8g (Discord) pour l'assistance sur l'impression 3D des pièces !  

# License :

- Le logiciel est sous licence GNU GPLv3 :

Le logiciel (code) est ouvert à tous. Tu es libre de l'utiliser, de le modifier et de le redistribuer. En contrepartie, si tu ameliores ou modifies ce logiciel, tes modifications **doivent également être publiées sous la même licence GPLv3** (principe du Copyleft). Cela garantit que le projet reste 100 % libre et open-source.

- Le schéma du câblage, modélisation 3d sont sous license CC BY-SA 4.0 : 

Tu peux imprimer, modifier, transformer et partager librement les fichiers 3D (FreeCAD) et les schémas électroniques (EasyEDA). En échange, tu dois **créditer l'auteur** (*MILKAA*) et redistribuer tes modifications **sous la même licence CC BY-SA 4.0**.

# Remierciments : 

Merci beaucoup à @wc8g (Discord) pour l'assistance sur l'impression 3D des pièces !

Merci également à @treguy et @arkelange (pseudo Discord) pour leurs aides sur FreeCAD. 

Et merci aux personnes qui m'ont soutenu durant le développement de ce projet. 

Merci aux travaux de HTX Studio. 

# Ressources : 

Email : milkaa.linux@gmail.com

Discord : @milka330_47221

PS : Resonance (par HOME) est la meilleur musique !  

N'hésitez surtout pas me contacter si vous avez besoin d'aide, suggestions, etc... ! 

MILKAA | Tout droits réservés. 