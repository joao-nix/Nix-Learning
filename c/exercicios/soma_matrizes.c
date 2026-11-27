#include <stdio.h>

int main(){

    int A[4][3], B[4][3], C[4][3];

    //for para preencher a matriz A, o preenchimento é linha por linha, 1;1,1;2,1;3,2;1,2;2...
    for(int i=0;i < 4;i++){
        for(int j = 0; j < 3; j++){
            scanf("%d", &A[i][j]);
        }
    }

    //matriz B
    for(int i=0;i < 4;i++){
        for(int j = 0; j < 3; j++){
            scanf("%d", &B[i][j]);
        }
    }

    //SOMA
    for(int i=0;i < 4;i++){
        for(int j = 0; j < 3; j++){
            C[i][j] = A[i][j] + B[i][j];
            printf("%d ", C[i][j]);
        }
        printf("\n");
    }
    return 0;
}