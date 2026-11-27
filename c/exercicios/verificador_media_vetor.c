#include <stdio.h>

int main(){
    int conjunto[10], soma =0, aux =0;
    float media = 0.0f;

    //leitura e artmazenamento dos numeros dentro do vetor
    for (int i=0; i < 10; i++){
        scanf("%d", &conjunto[i]);
    }

    //percorrer e somar os numeros
    for (int i=0; i < 10;i++){
        soma += conjunto[i];
    }

    media = soma / 10.0f;

    //if pra saber se um dos valores é == a média
    for (int i=0; i < 10; i++){
        if(conjunto[i] == media){
            printf("Há um número igual a média.");
            aux +=1;
            break;
        }
    }
    if (aux == 0){
        printf("Nao Há um número igual a média.");

    }

    
    return 0;
}
