/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Deux LEDs (avec resistances de protection) s'allument de maniere
 *  complementaire, en changeant d'etat chaque seconde.
 *****************************************************************
 *  Pinout :
 *      - led1 (D10 = PB_6) / LED rouge + resistance (ex. 220 ohms)
 *      - led2 (D11 = PA_7) / LED rouge + resistance (ex. 220 ohms)
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td01_ex02
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

DigitalOut led1(D10);
DigitalOut led2(D11);

int main()
{
    led1 = 1;                               // etats initiaux complementaires
    led2 = 0;

    while (true)
    {
        thread_sleep_for(1000);             // 1 s
        led1 = !led1;                       // les deux LEDs changent
        led2 = !led2;                       // d'etat en meme temps
    }
}
