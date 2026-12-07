---
lang: en
cle: amplificateur-bluetooth
titre: Bluetooth audio amplifier on a printed circuit board
resume: "A stereo Bluetooth amplifier on a four-layer PCB, from schematic to a factory-made board measured on the oscilloscope."
role: Co-designer, with Jérémie Arno Soppewe Tchawou
equipe: 2
periode: Winter 2026
contexte: "6GEI415 Electronic Design Methods (UQAC)"
technologies: [ESP32, MAX98357A, I2S, USB-C, Altium Designer]
ordre: 5
vedette: true
image:
  src: /images/ampli-bluetooth-prototype.webp
  alt: "Assembled green circuit board: ESP32 module, two amplifiers, USB-C connector, buttons and speaker terminals"
  credit: The prototype, manufactured and assembled at the factory.
preuves:
  - libelle: Design report and presentation video
    surDemande: true
---

## Context and problem

The course required designing a real printed circuit board from a specification: an audio amplifier that receives music from a phone over Bluetooth, powered by USB-C, with a switch, a status LED and a volume knob.

## My role

A two-person project with Jérémie Arno Soppewe Tchawou, from component selection to measurements on the manufactured board.

## Decisions

1. **An ESP32 at the core**: it receives audio over Bluetooth and outputs it digitally (I2S), with no extra converter.
2. **Two MAX98357A amplifiers**, one per channel: they take the digital signal directly and drive the speakers.
3. **Four layers with ground planes** and test points on the board, to reduce noise and diagnose the board once manufactured.

<figure><img src="/images/ampli-bluetooth-routage.webp" alt="Top layer routing of the PCB in Altium, red traces on a black background" loading="lazy"><figcaption>Top layer routing in Altium Designer.</figcaption></figure>

## Quality

Design rule check (DRC) and checklist review before sending to manufacturing. Once the board arrived, the power rails were measured on the oscilloscope: 3.3 V and 5 V as specified.

<figure><img src="/images/ampli-bluetooth-mesure-3v3.webp" alt="Rigol oscilloscope showing the board's 3.3 V supply measurement" loading="lazy"><figcaption>Measuring the 3.3 V rail on the manufactured board.</figcaption></figure>

## Outcome

A working board, manufactured and assembled at the factory, with manufacturing costs tracked.

## What I learned

Shipping a finished product forces you to think about manufacturing and diagnostics from the schematic on.
