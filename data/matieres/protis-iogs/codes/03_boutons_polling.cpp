/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Chaque LED suit l'etat de son bouton-poussoir (lecture par scrutation).
 *****************************************************************
 *  Pinout :
 *      - sw1 (D7 = PA_8) / bouton 1, supposé actif a l'etat HAUT
 *      - sw2 (D6 = PB_10) / bouton 2, idem
 *      - led1 (D10 = PB_6) / LED 1
 *      - led2 (D11 = PA_7) / LED 2
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td01_ex03
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

DigitalIn  sw1(D7);
DigitalIn  sw2(D6);
DigitalOut led1(D10);
DigitalOut led2(D11);

int main()
{
    while (true)
    {
        // Si le montage rend le bouton actif a l'etat bas, ecrire : led1 = !sw1;
        led1 = sw1;                         // la LED recopie l'entree
        led2 = sw2;
        thread_sleep_for(5);                // scrutation toutes les 5 ms
    }
}
