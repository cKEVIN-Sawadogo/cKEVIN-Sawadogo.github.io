---
lang: fr
cle: amplificateur-bluetooth
titre: Amplificateur audio Bluetooth sur circuit imprimé
resume: "Du schéma jusqu'à la carte sortie d'usine et mesurée à l'oscilloscope : j'ai conçu et routé ce circuit imprimé à quatre couches pour un amplificateur stéréo Bluetooth, puis je l'ai fait fabriquer."
role: "Conception et routage de la carte, commandes chez JLCPCB ; rapport coécrit avec Jérémie Arno Soppewe Tchawou"
equipe: 2
periode: Hiver 2026
contexte: "6GEI415 Méthodes de conception en électronique"
technologies: [ESP32, MAX98357A, I2S, USB-C, Altium Designer]
ordre: 5
vedette: true
vignette:
  src: /images/vignettes/amplificateur-bluetooth.webp
  alt: "Carte électronique verte assemblée de l'amplificateur Bluetooth, avec son module ESP32"
image:
  src: /images/ampli-bluetooth-prototype.webp
  alt: "Carte électronique verte assemblée : module ESP32, deux amplificateurs, connecteur USB-C, boutons et bornes de haut-parleurs"
  credit: Le prototype fabriqué et assemblé en usine.
preuves:
  - libelle: Rapport de conception et vidéo de présentation
    surDemande: true
---

## L’histoire

Ce cours m'a fait sortir de l'écran. Le défi : concevoir un vrai circuit imprimé à partir d'un cahier des charges, puis le faire fabriquer. Notre produit est un amplificateur audio qui reçoit la musique d'un téléphone par Bluetooth, s'alimente par USB-C et offre un interrupteur, un voyant et une molette de volume.

Tenir dans ses mains une carte que l'on a dessinée, puis la voir fonctionner, est une satisfaction particulière. C'est aussi un rappel utile : en électronique, une erreur de conception ne se corrige pas d'un simple commit.

## Mon rôle

Nous étions deux sur ce projet, Jérémie Arno Soppewe Tchawou et moi. Je me suis occupé de la carte elle-même, de l'écran jusqu'à l'usine :

- **la conception dans Altium Designer** : le schéma électronique et la configuration du projet ;
- **les empreintes des composants** : la forme et la taille réelles de chaque pièce, pour qu'elle trouve sa place exacte sur la carte ;
- **le routage** : le tracé des pistes de cuivre qui relient les composants sur les quatre couches ;
- **les commandes chez JLCPCB** : d'abord les composants, puis la fabrication et l'assemblage de la carte.

Le rapport de conception, nous l'avons écrit ensemble.

## Les choix qui ont compté

1. **Un ESP32 au cœur du système.** Il reçoit le son en Bluetooth et le transmet directement en numérique (I2S), sans convertisseur supplémentaire.
2. **Deux amplificateurs MAX98357A**, un par canal. Ils reçoivent ce signal numérique et alimentent directement les haut-parleurs.
3. **Quatre couches avec des plans de masse, et des points de test sur la carte.** Les plans de masse réduisent le bruit ; les points de test permettent de diagnostiquer la carte une fois fabriquée.

<figure><img src="/images/ampli-bluetooth-routage.webp" alt="Routage de la couche supérieure du circuit imprimé dans Altium, pistes rouges sur fond noir" loading="lazy"><figcaption>Routage de la couche supérieure dans Altium Designer.</figcaption></figure>

## Vérifier que ça marche

Avant l'envoi en fabrication, la carte a passé la vérification automatique des règles de conception (DRC) et une revue avec des listes de contrôle. Une fois la carte reçue, nous avons mesuré les alimentations à l'oscilloscope : le 3,3 V et le 5 V étaient conformes.

<figure><img src="/images/ampli-bluetooth-mesure-3v3.webp" alt="Oscilloscope Rigol affichant la mesure de l'alimentation 3,3 V de la carte" loading="lazy"><figcaption>Mesure de l'alimentation 3,3 V sur la carte fabriquée.</figcaption></figure>

## Le résultat

Une carte fabriquée et assemblée en usine, fonctionnelle, avec un suivi des coûts de fabrication.

## Ce que j’en retiens

Livrer un produit physique oblige à penser dès le schéma à sa fabrication et à son diagnostic. Je garde ce réflexe en logiciel : prévoir dès le départ comment on vérifiera que tout fonctionne.
