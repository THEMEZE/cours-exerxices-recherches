/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Reglage de la luminosite d'une LED par PWM avec deux boutons
 *  (augmenter / diminuer), uniquement par interruptions.
 *****************************************************************
 *  Pinout :
 *      - led (D7 = PA_8) / LED en PWM (TIM1)
 *      - swPlus (D10 = PB_6) / bouton +
 *      - swMoins (D11 = PA_7) / bouton -
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td01_ex05
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

PwmOut      led(D7);
InterruptIn swPlus(D10);
InterruptIn swMoins(D11);

volatile float rc = 0.5f;                   // rapport cyclique courant [0 ; 1]
const float PAS = 0.05f;                    // increment du rapport cyclique

void plus_ISR()
{
    if (rc <= 1.0f - PAS) rc += PAS;        // borne haute
    led.write(rc);
}

void moins_ISR()
{
    if (rc >= PAS) rc -= PAS;               // borne basse
    led.write(rc);
}

int main()
{
    led.period_us(1000);                    // 1 kHz : pas de scintillement visible
    led.write(rc);
    swPlus.fall(&plus_ISR);
    swMoins.fall(&moins_ISR);

    while (true)
    {
        thread_sleep_for(1000);
    }
}
