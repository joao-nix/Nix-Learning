#include <stdio.h>
 
int main() {
    int codigo1, codigo2, qntd1, qntd2, peca1, peca2;
    float valor1, valor2, total1, total2, totalpagar;

    scanf("%d", &codigo1);
    scanf("%d", &qntd1);
    scanf("%f", &valor1);
    total1 = qntd1 * valor1;

    scanf("%d", &codigo2);
    scanf("%d", &qntd2);
    scanf("%f", &valor2);
    total2 = qntd2 * valor2;
 
    totalpagar = total1 + total2;

    printf("VALOR A PAGAR: R$ %.2f\n", totalpagar);
    return 0;
}