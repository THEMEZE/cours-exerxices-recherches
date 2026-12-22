/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Un premier interrupteur allume une LED et un second l'eteint,
 *  uniquement par interruptions externes.
 *****************************************************************
 *  Pinout :
 *      - swOn (D7 = PA_8) / interrupteur ON
 *      - swOff (D6 = PB_10) / interrupteur OFF
 *      - led (D10 = PB_6) / LED + resistance
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td01_ex04
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

InterruptIn swOn(D7);
InterruptIn swOff(D6);
DigitalOut  led(D10);

void on_ISR()  { led = 1; }                 // routines courtes : une seule affectation
void off_ISR() { led = 0; }

int main()
{
    // fall : front descendant. Adapter en rise si le bouton est actif a l'etat haut
    swOn.fall(&on_ISR);
    swOff.fall(&off_ISR);

    while (true)
    {
        // Boucle vide : tout se passe en interruption.
        thread_sleep_for(1000);
    }
}
