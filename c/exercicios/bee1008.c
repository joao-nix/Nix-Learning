#include <stdio.h>
 
int main() {
    int funcionario;
    double horas, valorhora, salario;

    scanf("%d", &funcionario);
    scanf("%lf", &horas);
    scanf("%lf", &valorhora);

    salario = horas * valorhora;
    printf("NUMBER = %d\nSALARY = U$ %.2lf\n", funcionario, salario);
 
    return 0;
}