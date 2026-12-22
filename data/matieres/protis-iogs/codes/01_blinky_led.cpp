/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Fait clignoter la LED LD2 de la Nucleo (1 Hz) et affiche un message
 *  a la mise sous tension.
 *****************************************************************
 *  Pinout :
 *      - led_ld2 (LED1 = PA_5) / LED LD2 de la carte
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td01_ex01
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

#define WAIT_TIME_MS 500                    // duree de chaque etat (ms)

DigitalOut led_ld2(LED1);                   // LED1 = LD2 sur la Nucleo

int main()
{
    printf("Hello L476RG - LEnsE !! \r\n");

    while (true)
    {
        led_ld2 = !led_ld2;                 // inverse l'etat de la LED
        thread_sleep_for(WAIT_TIME_MS);     // attente (ms) : periode = 2 x 500 ms
    }
}
