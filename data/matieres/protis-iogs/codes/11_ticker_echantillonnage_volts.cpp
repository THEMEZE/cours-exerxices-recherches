/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Echantillonnage periodique (Ticker) de l'entree A0 ; affichage de la
 *  tension en volts dans la boucle principale. S1 bascule a chaque
 *  echantillon, S2 encadre la routine pour mesurer sa duree.
 *****************************************************************
 *  Pinout :
 *      - outS1 (PA_4) / bascule a chaque echantillon : periode = 2 Te
 *      - outS2 (PA_5) / encadre la routine d'echantillonnage
 *      - inE1 (PA_0) / entree analogique E1, 0 - 3,3 V
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td02_ex02
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

DigitalOut outS1(PA_4);
DigitalOut outS2(PA_5);
AnalogIn   inE1(PA_0);

Ticker tik;

#define TE_MS 200ms                         // periode d'echantillonnage (fe = 5 Hz)

volatile int   counter      = 0;            // numero du dernier echantillon
volatile float analog_value = 0.0f;         // [0 ; 1]
volatile bool  nouveau      = false;        // drapeau : echantillon pret

void sampling()                             // ISR du Ticker : courte, sans printf
{
    outS2 = 1;
    outS1 = !outS1;
    analog_value = inE1.read();
    counter++;
    nouveau = true;
    outS2 = 0;                              // largeur de S2 = duree de l'acquisition
}

int main()
{
    printf("ProTIS / LEnsE \r\n");
    tik.attach(&sampling, TE_MS);

    while (true)
    {
        if (nouveau)
        {
            nouveau = false;
            float volts = analog_value * 3.3f;                  // tension en V
            printf("Measure [%d] = %.3f V\r\n", (int)counter, volts);
        }
        thread_sleep_for(1);
    }
}
