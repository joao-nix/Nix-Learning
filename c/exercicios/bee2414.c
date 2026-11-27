#include<stdio.h>


int main(){


    int num, maior_num = 0;


    do{


        while(1){
          scanf("%d", &num);
          if(num < 0 || num > 1000){
                printf("Número inválido, digie um valor entre 1 e 1000\n");
          }else{
            break;
          }
         
        }
        while(num < 0 || num > 1000);


        if(num > maior_num){
            maior_num = num;
        }


    }while(num != 0);


    printf("%d\n", maior_num);


    return 0;


}
