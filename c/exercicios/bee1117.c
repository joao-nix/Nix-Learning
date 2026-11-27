#include <stdio.h>

int main() {
    double nota;
    int quantidade = 0;
    double soma = 0;

    while (quantidade < 2) {
        scanf("%lf", &nota);

        if (nota < 0 || nota > 10) {
            printf("nota invalida\n");
        } else {
            soma += nota;
            quantidade++;
        }
    }

    printf("media = %.2lf\n", soma / 2);

    return 0;
}