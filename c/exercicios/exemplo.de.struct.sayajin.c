#include <stdio.h>
#include <string.h>

typedef struct _sayajin {
    char nome[20];
    int hp;
    int ataque;
} saiyajin;

int main() {
    saiyajin renan, pietro;

    //pietro
    strcpy(pietro.nome, "Nixudo");
    pietro.hp = 300;
    pietro.ataque = 21;

    printf("--- FICHA DO SAYAJIN ---\n");
    printf("Nome: %s\n", pietro.nome);
    printf("Idade: %d anos\n", pietro.hp);
    printf("Poder de Luta: %.1f\n", pietro.ataque);



    //renan
    strcpy(renan.nome, "Nixudo");
    renan.hp = 300;
    renan.ataque = 17;

    printf("--- FICHA DO SAYAJIN ---\n");
    printf("Nome: %s\n", renan.nome);
    printf("Idade: %d anos\n", renan.hp);
    printf("Poder de Luta: %.1f\n", renan.ataque);
    

    while (pietro.hp > 0 && renan.hp > 0);
        printf("HP do Pietro esta em %d", pietro.hp);
        printf("HP do Renan esta em %d", renan.hp);

        pietro.hp -= renan.ataque;
        printf("Pietro atacouuuuuuu - %d pro renan", pietro.ataque);

        pietro.hp -= renan.ataque;
        printf("Pietro atacouuuuuuu - %d pro renan", pietro.ataque);




    return 0;
}