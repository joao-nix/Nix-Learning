#include <stdio.h>


int main() {
    double A, B, C, num;


    scanf("%lf %lf %lf", &A, &B, &C);


   
    if (A < B) {
        num = A;
        A = B;
        B = num;
    }


    if (A < C) {
        num = A;
        A = C;
        C = num;
    }


   
    if (A >= B + C) {
        printf("NAO FORMA TRIANGULO\n");
        return 0;
    }


   
    if (A * A == B * B + C * C)
        printf("TRIANGULO RETANGULO\n");
    else if (A * A > B * B + C * C)
        printf("TRIANGULO OBTUSANGULO\n");
    else
        printf("TRIANGULO ACUTANGULO\n");


   
    if (A == B && B == C)
        printf("TRIANGULO EQUILATERO\n");
    else if (A == B || A == C || B == C)
        printf("TRIANGULO ISOSCELES\n");


    return 0;
}
