/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Pilotage d'un bandeau de LEDs RGB 12 V par trois MOSFET IRL540 :
 *  l'intensite de chaque couleur est imposee par une tension analogique.
 *****************************************************************
 *  Pinout :
 *      - pwmR (PB_6 / D10) / PWM1 -> grille du MOSFET rouge
 *      - pwmG (PC_7 / D9) / PWM2 -> grille du MOSFET vert
 *      - pwmB (PB_10 / D6) / PWM -> grille du MOSFET bleu
 *      - inE1 (PA_0) / consigne rouge, inE2 (PA_1) / consigne vert
 *      - inPot (PB_0 / A3) / consigne bleu (potentiometre)
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td04_ex02
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"
#include <math.h>

#define GAMMA 2.2f                          // correction de perception (mettre 1.0f pour la desactiver)

PwmOut   pwmR(PB_6);
PwmOut   pwmG(PC_7);
PwmOut   pwmB(PB_10);
AnalogIn inE1(PA_0);
AnalogIn inE2(PA_1);
AnalogIn inPot(PB_0);
Ticker   tik;

float gamma_corr(float c)                   // c dans [0 ; 1] -> c^GAMMA
{
    return powf(c, GAMMA);
}

void update()                               // toutes les 20 ms
{
    pwmR.write(gamma_corr(inE1.read()));
    pwmG.write(gamma_corr(inE2.read()));
    pwmB.write(gamma_corr(inPot.read()));
}

int main()
{
    pwmR.period_us(1000);                   // 1 kHz : pas de scintillement visible
    pwmG.period_us(1000);
    pwmB.period_us(1000);
    tik.attach(&update, 20ms);

    while (true)
    {
        thread_sleep_for(100);              // tout se passe dans le Ticker
    }
}
