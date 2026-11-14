Ce document est utile si vous souhaitez connaitre quelles moyens sont utilisées pour que certains composants communiquent : 

# UWB TWR : 

Robot-Poubelle utilise le module d'EBYTE, le EWT550-7G9T10SP.

La communication se déroule via l'UART, sur les canaux : 

- CH5 (6489.5 MHz)
- CH9 (7987.2 MHz)

Le module dispose :

- TX (Transmit / Transmettre) : Pin par laquelle l'appareil (l'ESP32) envoie des données.

- RX (Receive / Recevoir) : Pin par laquelle l'appareil (l'ESP32) reçoit des données.


