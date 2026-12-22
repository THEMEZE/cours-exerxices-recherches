/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Application integree : la position du potentiometre regle la luminosite
 *  d'une LED (acquisition / traitement / commande). Affiche V et RC.
 *****************************************************************
 *  Pinout :
 *      - pot (A0 = PA_0) / potentiometre
 *      - led (D7 = PA_8) / LED en PWM
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td01_ex06 et td01_ex09
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

AnalogIn pot(A0);
PwmOut   led(D7);

int main()
{
    led.period_us(1000);                    // PWM a 1 kHz
    int compteur = 0;

    while (true)
    {
        // 1) acquisition
        float mesure = pot.read();          // [0 ; 1]

        // 2) traitement (ici identite ; essayer 1.0f - mesure, ou un gamma)
        float rapport_cyclique = mesure;

        // 3) commande
        led.write(rapport_cyclique);

        // affichage tous les 200 ms (20 x 10 ms), dans la boucle principale
        if (++compteur >= 20)
        {
            compteur = 0;
            printf("V = %.3f V   RC = %.0f %%\r\n", mesure * 3.3f, rapport_cyclique * 100.0f);
        }
        thread_sleep_for(10);
    }
}
