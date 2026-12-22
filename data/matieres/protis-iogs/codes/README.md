# Codes MBED du projet ProTIS (Nucléo L476RG / carte TUNIS)

Tous les programmes ont l'en-tête ProTIS (rôle, brochage, carte, auteur) et sont commentés.
Ils sont à copier dans `main.cpp` d'un projet de base `hello-L476RG` (Mbed OS 6.17, Keil uVision).

**Statut** : la syntaxe C++ a été vérifiée avec un simulacre minimal de `mbed.h` ; les programmes
n'ont PAS été compilés avec Mbed OS ni testés sur carte. À valider sur matériel, puis à compléter
(auteur, date, valeurs d'étalonnage).

| Fichier | Exercice | Rôle |
|---|---|---|
| 00_template_protis.cpp | tous | gabarit de fichier principal |
| 01_blinky_led.cpp | td01 ex01 | clignotement de LD2 |
| 02_leds_complementaires.cpp | td01 ex02 | 2 LEDs complémentaires |
| 03_boutons_polling.cpp | td01 ex03 | boutons par scrutation |
| 04_interruptions_on_off.cpp | td01 ex04 | ON/OFF par interruptions |
| 05_interruption_drapeau_bouton_nucleo.cpp | td01 ex04 / td02 ex01 | ISR + drapeau |
| 06_pwm_boutons_luminosite.cpp | td01 ex05 | luminosité par 2 boutons |
| 07_lecture_analogique_console.cpp | td01 ex06 | ADC → volts → console |
| 08_potentiometre_vers_pwm_led.cpp | td01 ex06 / ex09 | acquisition-traitement-commande |
| 09_ticker_led_et_activation.cpp | td01 ex07 | Ticker + attach/detach |
| 10_interrupt_template_mesure_temps.cpp | td02 ex01 | mesure de durée du printf |
| 11_ticker_echantillonnage_volts.cpp | td02 ex02 | échantillonnage, tension en V |
| 12_moyenne_glissante_10_dac.cpp | td03 ex01 | moyenne glissante → DAC |
| 13_capteur_moyenne_N_points.cpp | td03 ex02 | capteur moyenné sur N points |
| 14_moteur_cc_pont_en_h_encodeur.cpp | td04 ex01 | moteur CC + encodeur |
| 15_bandeau_leds_rgb.cpp | td04 ex02 | bandeau RGB (3 MOSFET) |
| 16_capteur_vers_moteur_premier_systeme.cpp | td05 ex01 | capteur → moteur |

## Points d'attention
- `PA_4` (S1) est un DAC sur la carte TUNIS : ne pas le déclarer en `DigitalOut` dans le programme 12.
- `PA_5` = LED LD2 = sortie S2 (BNC).
- Le comptage de l'encodeur (979,2 comptes/tour) et le niveau du drapeau `EF` sont à confirmer dans les documentations.
- Les entrées BNC de la carte TUNIS sont (d'après le schéma) couplées en alternatif.
