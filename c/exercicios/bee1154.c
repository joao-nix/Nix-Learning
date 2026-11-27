#include <stdio.h>

int main() {
    int idade;
    int soma = 0;
    int quantidade = 0;

    while (1) {
        scanf("%d", &idade);

        if (idade < 0) {
            break;
        }

        soma += idade;
        quantidade++;
    }

    double media = (double)soma / quantidade;

    printf("%.2lf\n", media);

    return 0;
}