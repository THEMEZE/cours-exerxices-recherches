/*
 *  Structure of a main file for embedded project @ ProTIS/LEnsE
 *
 *  Bouton bleu de la Nucleo : la routine leve un drapeau ; le traitement
 *  (inversion de la LED, affichage) est fait dans la boucle principale.
 *****************************************************************
 *  Pinout :
 *      - bouton (PC_13) / bouton B1, actif a l'etat bas
 *      - led (LED1 = PA_5) / LED LD2
 *****************************************************************
 *  Target : Nucleo L476RG (+ carte TUNIS si indique) / Mbed OS 6
 *  (code non compile dans l'environnement de redaction : a tester sur carte)
 *****************************************************************
 *  Author : (binome) - Creation : (date)
 *  Exercice associe : td01_ex04 / td02_ex01 (variante recommandee)
 *****************************************************************
 *  ProTIS / https://lense.institutoptique.fr/
 *      Based on Mbed OS 6 example : mbed-os-example-blinky-baremetal
 */

#include "mbed.h"

InterruptIn bouton(PC_13, PullUp);          // PullUp : niveau haut au repos
DigitalOut  led(LED1);

volatile bool changement = false;           // drapeau partage ISR <-> main
volatile int  nb_appuis  = 0;

void appui()                                // ISR : tres courte
{
    changement = true;
    nb_appuis++;
}

int main()
{
    bouton.fall(&appui);                    // front descendant = appui

    while (true)
    {
        if (changement)
        {
            changement = false;
            led = !led;
            printf("Appui detecte : %d\r\n", (int)nb_appuis);
        }
        thread_sleep_for(10);               // laisse le microcontroleur au repos
    }
}
