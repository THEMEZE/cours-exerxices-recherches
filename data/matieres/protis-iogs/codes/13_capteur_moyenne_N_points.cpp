/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Acquisition a intervalle regulier d'un capteur analogique avec moyenne
 *  par blocs de N points ; conversion en volts puis en grandeur physique.
 *****************************************************************
 *  Pinout :
 *      - inCapteur (PA_0) / sortie du capteur analogique, 0 - 3,3 V MAX
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td03_ex02
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

#define N 16                                // points par moyenne
#define TE 10ms                             // fe = 100 Hz -> mise a jour toutes les 160 ms

// Loi d'etalonnage du capteur : V = A * G + B  (A et B a determiner par etalonnage)
const float A = 0.010f;                     // V par unite de grandeur (exemple : 10 mV/degC)
const float B = 0.000f;                     // V (offset)

AnalogIn inCapteur(PA_0);
Ticker   tik;

volatile float somme  = 0.0f;
volatile int   nb     = 0;
volatile float moyenne = 0.0f;              // moyenne en [0 ; 1]
volatile bool  pret    = false;

void sampling()                             // ISR : lecture et somme uniquement
{
    somme += inCapteur.read();
    if (++nb == N)
    {
        moyenne = somme / N;
        somme = 0.0f;
        nb = 0;
        pret = true;
    }
}

int main()
{
    tik.attach(&sampling, TE);

    while (true)
    {
        if (pret)
        {
            pret = false;
            float volts = moyenne * 3.3f;
            float grandeur = (volts - B) / A;                  // loi inverse
            printf("V = %.3f V -> G = %.2f\r\n", volts, grandeur);
        }
        thread_sleep_for(1);
    }
}
