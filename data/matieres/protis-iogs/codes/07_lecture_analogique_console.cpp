/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Lit la tension d'un potentiometre sur A0 et l'affiche en volts sur la
 *  console serie toutes les 200 ms.
 *****************************************************************
 *  Pinout :
 *      - pot (A0 = PA_0) / curseur du potentiometre (0 - 3,3 V)
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td01_ex06
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

AnalogIn pot(A0);

int main()
{
    printf("ProTIS / LEnsE - lecture analogique\r\n");

    while (true)
    {
        float lecture = pot.read();         // float entre 0.0 et 1.0 (ADC 12 bits)
        float tension = lecture * 3.3f;     // conversion en volts (Vref = 3,3 V)
        printf("read = %.4f -> V = %.3f V\r\n", lecture, tension);
        thread_sleep_for(200);
    }
}
