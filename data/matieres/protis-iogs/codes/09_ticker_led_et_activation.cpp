/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Un Ticker inverse une LED toutes les 0,5 s ; un bouton active ou
 *  desactive ce clignotement (attach / detach), uniquement par interruptions.
 *****************************************************************
 *  Pinout :
 *      - led (D10 = PB_6) / LED + resistance
 *      - sw (D7 = PA_8) / bouton d'activation
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td01_ex07
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

Ticker      tik;
InterruptIn sw(D7);
DigitalOut  led(D10);

volatile bool actif = false;                // etat du clignotement

void tik_ISR()                              // appelee toutes les 500 ms quand actif
{
    led = !led;
}

void sw_ISR()                               // bascule actif / inactif
{
    actif = !actif;
    if (actif) tik.attach(&tik_ISR, 500ms); // demarre la routine periodique
    else       tik.detach();                // l'arrete
}

int main()
{
    sw.fall(&sw_ISR);                       // bouton actif a l'etat bas (a adapter)
    while (true)
    {
        thread_sleep_for(1000);
    }
}
