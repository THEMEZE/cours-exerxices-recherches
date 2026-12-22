/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Pilotage en vitesse d'un moteur a courant continu par le pont en H de la
 *  carte TUNIS : vitesse imposee par E1, sens par le bouton de la Nucleo ;
 *  mesure de la vitesse par l'encodeur en quadrature.
 *****************************************************************
 *  Pinout :
 *      - pwm1 (PB_6 / D10) / entree IN1 du pont en H
 *      - pwm2 (PC_7 / D9) / entree IN2 du pont en H
 *      - ef (PA_7 / D11) / drapeau de defaut du pont (EF)
 *      - inE1 (PA_0) / consigne de vitesse, 0 - 3,3 V
 *      - inBP (PC_13) / bouton : inverse le sens
 *      - encA (PB_8) / voie A de l'encodeur, encB (PB_9) / voie B
 *      - outS1 (PA_4), outS2 (PA_5) / recopie des voies A et B (BNC)
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td04_ex01
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

// Constantes du moteur (a confirmer dans la documentation Pololu)
#define COMPTES_PAR_TOUR 979.2f             // 48 comptes (x4) x 20,4 de reduction

PwmOut      pwm1(PB_6);
PwmOut      pwm2(PC_7);
DigitalIn   ef(PA_7);                       // niveau actif a verifier (documentation du pont)
AnalogIn    inE1(PA_0);
InterruptIn inBP(PC_13);
InterruptIn encA(PB_8);
DigitalIn   encB(PB_9);
DigitalOut  outS1(PA_4);
DigitalOut  outS2(PA_5);

Ticker tikCommande;                         // mise a jour de la commande (20 ms)
Ticker tikVitesse;                          // calcul de la vitesse (100 ms)

volatile bool sens    = true;               // true : sens 1 (PWM sur IN1)
volatile long comptes = 0;                  // position de l'encodeur (comptes)
volatile bool vitesse_prete = false;
volatile float vitesse_tr_min = 0.0f;
long comptes_precedent = 0;

void change_sens() { sens = !sens; }        // ISR du bouton

void isr_encodeur()                         // front montant OU descendant de A
{
    outS1 = encA;                           // recopie pour observation a l'oscilloscope
    outS2 = encB;
    if (encA == encB) comptes++;            // le sens de comptage depend du cablage :
    else              comptes--;            // inverser le test si besoin
}

void commande()                             // toutes les 20 ms
{
    float rc = inE1.read();                 // consigne : rapport cyclique 0 .. 1
    if (sens) { pwm2.write(0.0f); pwm1.write(rc); }
    else      { pwm1.write(0.0f); pwm2.write(rc); }
}

void calcul_vitesse()                       // toutes les 100 ms
{
    long c = comptes;
    long delta = c - comptes_precedent;
    comptes_precedent = c;
    // n [tr/min] = 60 * delta / (comptes par tour * dt)   avec dt = 0,1 s
    vitesse_tr_min = 60.0f * (float)delta / (COMPTES_PAR_TOUR * 0.1f);
    vitesse_prete = true;
}

int main()
{
    pwm1.period_us(50);                     // 20 kHz (inaudible)
    pwm2.period_us(50);
    pwm1.write(0.0f);
    pwm2.write(0.0f);

    inBP.fall(&change_sens);
    encA.rise(&isr_encodeur);
    encA.fall(&isr_encodeur);
    tikCommande.attach(&commande, 20ms);
    tikVitesse.attach(&calcul_vitesse, 100ms);

    while (true)
    {
        if (vitesse_prete)
        {
            vitesse_prete = false;
            printf("sens=%d  vitesse = %.1f tr/min\r\n", (int)sens, vitesse_tr_min);
        }
        thread_sleep_for(5);
    }
}
