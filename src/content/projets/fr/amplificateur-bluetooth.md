---
lang: fr
cle: amplificateur-bluetooth
titre: Amplificateur audio Bluetooth sur circuit imprimé
resume: "Un amplificateur stéréo Bluetooth sur circuit imprimé quatre couches, du schéma à la carte fabriquée en usine et mesurée à l'oscilloscope."
role: Co-concepteur, en binôme avec Jérémie Arno Soppewe Tchawou
equipe: 2
periode: Hiver 2026
contexte: "6GEI415 Méthodes de conception en électronique"
technologies: [ESP32, MAX98357A, I2S, USB-C, Altium Designer]
ordre: 5
vedette: true
image:
  src: /images/ampli-bluetooth-prototype.webp
  alt: "Carte électronique verte assemblée : module ESP32, deux amplificateurs, connecteur USB-C, boutons et bornes de haut-parleurs"
  credit: Le prototype fabriqué et assemblé en usine.
preuves:
  - libelle: Rapport de conception et vidéo de présentation
    surDemande: true
---

## Le contexte et le problème

Le cours demandait de concevoir un vrai circuit imprimé à partir d'un cahier des charges : un amplificateur audio qui reçoit la musique d'un téléphone par Bluetooth, alimenté par USB-C, avec un interrupteur, un voyant et une molette de volume.

## Mon rôle

Projet mené en binôme avec Jérémie Arno Soppewe Tchawou, du choix des composants jusqu'aux mesures sur la carte fabriquée.

## Les décisions

1. **Un ESP32 comme cœur du système** : il reçoit le son en Bluetooth et le transmet en numérique (I2S), sans convertisseur supplémentaire.
2. **Deux amplificateurs MAX98357A**, un par canal : ils reçoivent directement le signal numérique et attaquent les haut-parleurs.
3. **Quatre couches avec plans de masse** et des points de test sur la carte, pour réduire le bruit et pouvoir diagnostiquer la carte une fois fabriquée.

<figure><img src="/images/ampli-bluetooth-routage.webp" alt="Routage de la couche supérieure du circuit imprimé dans Altium, pistes rouges sur fond noir" loading="lazy"><figcaption>Routage de la couche supérieure dans Altium Designer.</figcaption></figure>

## La qualité

Vérification des règles de conception (DRC) et revue avec des listes de contrôle avant l'envoi en fabrication. Une fois la carte reçue, mesure des alimentations à l'oscilloscope : 3,3 V et 5 V conformes.

<figure><img src="/images/ampli-bluetooth-mesure-3v3.webp" alt="Oscilloscope Rigol affichant la mesure de l'alimentation 3,3 V de la carte" loading="lazy"><figcaption>Mesure de l'alimentation 3,3 V sur la carte fabriquée.</figcaption></figure>

## Le résultat

Une carte fabriquée et assemblée en usine, fonctionnelle, avec un suivi des coûts de fabrication.

## Ce que j'en retiens

Livrer un produit fini oblige à penser dès le schéma à la fabrication et au diagnostic.
