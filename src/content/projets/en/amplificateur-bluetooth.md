---
lang: en
cle: amplificateur-bluetooth
titre: Bluetooth audio amplifier on a printed circuit board
resume: "From the schematic to a factory-made board measured on the oscilloscope: I designed and routed this four-layer PCB for a stereo Bluetooth amplifier, then had it manufactured."
role: "Board design and routing, JLCPCB orders; report co-written with Jérémie Arno Soppewe Tchawou"
equipe: 2
periode: Winter 2026
contexte: "6GEI415 Electronic Design Methods (UQAC)"
technologies: [ESP32, MAX98357A, I2S, USB-C, Altium Designer]
ordre: 5
vedette: true
vignette:
  src: /images/vignettes/amplificateur-bluetooth.webp
  alt: "Assembled green circuit board of the Bluetooth amplifier, with its ESP32 module"
image:
  src: /images/ampli-bluetooth-prototype.webp
  alt: "Assembled green circuit board: ESP32 module, two amplifiers, USB-C connector, buttons and speaker terminals"
  credit: The prototype, manufactured and assembled at the factory.
preuves:
  - libelle: Design report and presentation video
    surDemande: true
---

## The story

This course took me away from the screen. The challenge: design a real printed circuit board from a set of requirements, then have it manufactured. Our product is an audio amplifier that receives music from a phone over Bluetooth, is powered through USB-C, and has a power switch, an indicator light and a volume knob.

Holding a board you drew yourself, then seeing it work, is a special kind of satisfaction. It is also a useful reminder: in electronics, a design mistake cannot be fixed with a simple commit.

## My role

We were two on this project, Jérémie Arno Soppewe Tchawou and I. I took care of the board itself, from the screen to the factory:

- **the design in Altium Designer**: the schematic and the project setup;
- **the component footprints**: the real shape and size of each part, so it lands exactly in place on the board;
- **the routing**: drawing the copper traces that connect the components across the four layers;
- **the orders at JLCPCB**: first the components, then the manufacturing and assembly of the board.

We wrote the design report together.

## The choices that mattered

1. **An ESP32 at the heart of the system.** It receives audio over Bluetooth and passes it on digitally (I2S), with no extra converter.
2. **Two MAX98357A amplifiers**, one per channel. They take that digital signal and drive the speakers directly.
3. **Four layers with ground planes, and test points on the board.** The ground planes reduce noise; the test points make the board easy to diagnose once manufactured.

<figure><img src="/images/ampli-bluetooth-routage.webp" alt="Top layer routing of the printed circuit board in Altium, red traces on a black background" loading="lazy"><figcaption>Top layer routing in Altium Designer.</figcaption></figure>

## Making sure it works

Before manufacturing, the board passed the automatic design rule check (DRC) and a checklist review. Once the board arrived, we measured the power rails with an oscilloscope: the 3.3 V and 5 V rails were within spec.

<figure><img src="/images/ampli-bluetooth-mesure-3v3.webp" alt="Rigol oscilloscope showing the measurement of the board's 3.3 V rail" loading="lazy"><figcaption>Measuring the 3.3 V rail on the manufactured board.</figcaption></figure>

## The outcome

A board manufactured and assembled at the factory, working, with manufacturing costs tracked.

## What I learned

Shipping a physical product forces you to think about manufacturing and diagnosis from the very first schematic. I keep that habit in software: plan from the start how you will check that everything works.
