#include <stdio.h>
int main(){


    int N;
    char nome[100];
    double grau_dificuldade, nota, soma, maior, menor, resultado;


    if (scanf("%d", &N)==1){
        for (int i = 0; i< N; i++){
            scanf("%s", nome);
            scanf("%lf", &grau_dificuldade);
            soma = 0.0;
            maior = -1.0;
            menor = 11.0;


            for (int j = 0; j < 7; j++){
                scanf("%lf", &nota);
                soma += nota;
               
                if (nota > maior)
                    maior = nota;
                if (nota < menor)
                    menor = nota;
           
            }
            soma = soma - maior - menor;
            resultado = soma * grau_dificuldade;
            printf("%s %.2f\n", nome, resultado);
        }




       
    }






    return 0;
}
