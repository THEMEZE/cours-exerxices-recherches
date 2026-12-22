/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Premier systeme : la grandeur physique mesuree par le capteur analogique
 *  (moyennee sur N points) commande la vitesse du moteur ; le bouton de la
 *  Nucleo inverse le sens. Loi : vitesse lineaire saturee entre G_MIN et G_MAX.
 *****************************************************************
 *  Pinout :
 *      - inCapteur (PA_0) / capteur analogique, 0 - 3,3 V MAX
 *      - pwm1 (PB_6 / D10), pwm2 (PC_7 / D9) / pont en H de la carte TUNIS
 *      - inBP (PC_13) / bouton : sens de rotation
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td05_ex01
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

// ---------------- Parametres de la loi de commande (a adapter au capteur) ----------------
#define N_MOYENNE 16                        // points par moyenne
#define TE        10ms                      // fe = 100 Hz
const float A     = 0.010f;                 // sensibilite du capteur : V par unite de G
const float B     = 0.000f;                 // offset du capteur : V
const float G_MIN = 20.0f;                  // en dessous : moteur a l'arret
const float G_MAX = 40.0f;                  // au dessus   : pleine vitesse

AnalogIn    inCapteur(PA_0);
PwmOut      pwm1(PB_6);
PwmOut      pwm2(PC_7);
InterruptIn inBP(PC_13);
Ticker      tik;

volatile float somme = 0.0f;
volatile int   nb = 0;
volatile float moyenne = 0.0f;
volatile bool  pret = false;
volatile bool  sens = true;

// ----- Acquisition : ISR courte -----
void sampling()
{
    somme += inCapteur.read();
    if (++nb == N_MOYENNE)
    {
        moyenne = somme / N_MOYENNE;
        somme = 0.0f; nb = 0;
        pret = true;
    }
}

void change_sens() { sens = !sens; }

// ----- Loi de commande : fonction pure, testable sans materiel -----
float loi_commande(float G)
{
    float alpha = (G - G_MIN) / (G_MAX - G_MIN);   // lineaire entre G_MIN et G_MAX
    if (alpha < 0.0f) alpha = 0.0f;                // saturation basse
    if (alpha > 1.0f) alpha = 1.0f;                // saturation haute
    return alpha;
}

// ----- Commande : ecrit les PWM selon le sens -----
void appliquer_pwm(float alpha, bool sens_moteur)
{
    if (sens_moteur) { pwm2.write(0.0f); pwm1.write(alpha); }
    else             { pwm1.write(0.0f); pwm2.write(alpha); }
}

int main()
{
    pwm1.period_us(50);                     // 20 kHz
    pwm2.period_us(50);
    appliquer_pwm(0.0f, true);

    inBP.fall(&change_sens);
    tik.attach(&sampling, TE);

    while (true)
    {
        if (pret)
        {
            pret = false;
            float volts = moyenne * 3.3f;
            float G = (volts - B) / A;                      // grandeur physique
            float alpha = loi_commande(G);
            appliquer_pwm(alpha, sens);
            printf("G = %.2f  alpha = %.2f  sens = %d\r\n", G, alpha, (int)sens);
        }
        thread_sleep_for(1);
    }
}
