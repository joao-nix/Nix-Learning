#include <stdio.h>

int main() {
    int M, N;
    
    while (1) {
        scanf("%d %d", &M, &N);

        if (M == N) {
            break;
        }

        int menor, maior;
        int soma = 0;

        if (M < N) {
            menor = M;
            maior = N;
        } else {
            menor = N;
            maior = M;
        }

        for (int i = menor; i <= maior; i++) {
            if (i % 2 == 0) {
                soma += i;
            }
        }

        printf("%d\n", soma);
    }

    return 0;
}