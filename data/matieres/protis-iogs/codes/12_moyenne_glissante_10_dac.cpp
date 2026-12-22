/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Moyenne glissante de 10 echantillons de E1, restituee sur la sortie
 *  analogique S1 (DAC) ; fe = 1 kHz fixee par un Ticker.
 *****************************************************************
 *  Pinout :
 *      - inE1 (PA_0) / entree analogique E1 (couplee en alternatif sur TUNIS)
 *      - outS1 (PA_4) / sortie analogique DAC1 (BNC S1)
 *      - marker (PA_5) / marqueur de duree de la routine (BNC S2, LED LD2)
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td03_ex01
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

#define N 10                                // taille de la fenetre de moyenne

AnalogIn   inE1(PA_0);
AnalogOut  outS1(PA_4);                     // PA_4 = DAC : ne plus l'utiliser en DigitalOut
DigitalOut marker(PA_5);

Ticker tik;

float buffer[N];                            // tampon circulaire des N derniers echantillons
int   idx = 0;                              // prochain indice d'ecriture
float somme = 0.0f;                         // somme courante du tampon

void sampling()
{
    marker = 1;
    float x = inE1.read();                  // nouvel echantillon [0 ; 1]
    somme += x - buffer[idx];               // retire le plus ancien, ajoute le nouveau
    buffer[idx] = x;
    idx = (idx + 1) % N;                    // avance circulaire
    outS1.write(somme / N);                 // moyenne vers le DAC
    marker = 0;
}

int main()
{
    // Pre-remplissage a 0 (regime transitoire sur les N-1 premiers echantillons)
    for (int i = 0; i < N; i++) buffer[i] = 0.0f;

    tik.attach(&sampling, 1ms);             // fe = 1 kHz
    while (true)
    {
        wait_us(10);
    }
}
