/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Interruption externe sur le bouton de la Nucleo : a chaque appui,
 *  inversion de S1, comptage, affichage ; S2 encadre l'affichage (mesure de duree).
 *****************************************************************
 *  Pinout :
 *      - outS1 (PA_4) / sortie du systeme, basculee a chaque appui (BNC S1)
 *      - outS2 (PA_5) / impulsion encadrant le printf (BNC S2)
 *      - inBP (PC_13) / bouton bleu, actif BAS, interruption sur front descendant
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td02_ex01
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

DigitalOut outS1(PA_4);
DigitalOut outS2(PA_5);
InterruptIn inBP(PC_13);                    // bouton utilisateur (bleu)

volatile int counter = 0;                   // nombre d'appuis

// ISR : volontairement avec printf pour MESURER sa duree a l'oscilloscope.
// En application reelle, lever un drapeau et afficher dans main.
void increment_cpt()
{
    outS1 = !outS1;                         // S1 bascule a chaque appui (periode = 2 appuis)
    counter++;
    outS2 = 1;                              // debut de la zone mesuree
    printf("Button OK : %d \r\n", (int)counter);
    outS2 = 0;                              // fin : largeur de S2 = duree du printf
}

int main()
{
    printf("ProTIS / LEnsE \r\n");
    inBP.fall(&increment_cpt);              // front descendant = appui

    while (true)
    {
        wait_us(10);                        // boucle principale sans tache utile
    }
}
