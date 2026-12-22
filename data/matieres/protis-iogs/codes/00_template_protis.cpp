/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Modele de fichier principal ProTIS : a copier pour tout nouveau programme.
 *  Decrire ici en 2 lignes le role du programme (pas son fonctionnement).
 *****************************************************************
 *  Pinout :
 *      - outS1 (PA_4) / sortie du systeme (DAC1 / BNC S1 sur TUNIS)
 *      - outS2 (PA_5) / sortie de mesure du temps (BNC S2) - partage la LED LD2
 *      - inBP (PC_13) / bouton bleu, actif a l'etat BAS
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : tous
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

// ---------------------------------------------------------------
// 1. Declaration des entrees / sorties (hors de toute fonction)
// ---------------------------------------------------------------
DigitalOut outS1(PA_4);
DigitalOut outS2(PA_5);
InterruptIn inBP(PC_13);

// ---------------------------------------------------------------
// 2. Variables globales (volatile si partagees avec une ISR)
// ---------------------------------------------------------------
volatile int counter = 0;

// ---------------------------------------------------------------
// 3. Routines d'interruption : tres courtes, sans printf ni attente
// ---------------------------------------------------------------
void isr_bouton()
{
    counter++;
}

// ---------------------------------------------------------------
// 4. Programme principal : initialisation puis boucle infinie
// ---------------------------------------------------------------
int main()
{
    printf("ProTIS / LEnsE \r\n");          // message d'identification
    inBP.fall(&isr_bouton);                 // bouton actif a l'etat bas

    while (true)
    {
        // acquisition -> traitement -> commande
        thread_sleep_for(10);
    }
}
