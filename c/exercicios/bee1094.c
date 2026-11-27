#include <stdio.h>
int main(){


    int N, quantia, total_geral = 0, total_coelhos = 0, total_ratos = 0, total_sapos = 0;
    char tipo;


    if (scanf("%d", &N) == 1) {
        for (int i = 0; i < N; i++) {
            scanf("%d %c", &quantia, &tipo);
            total_geral += quantia;
            if (tipo == 'C'){
                total_coelhos += quantia;
            } else if (tipo == 'R') {
                total_ratos += quantia;
            } else if (tipo == 'S'){
                total_sapos += quantia;
            }
        }
        double p_coelhos = ((double)total_coelhos / total_geral) * 100.0;
        double p_ratos = ((double)total_ratos / total_geral) * 100.0;
        double p_sapos = ((double)total_sapos / total_geral) * 100.0;


        // Exibe os resultados exatamente como o Beecrowd exige
        printf("Total: %d cobaias\n", total_geral);
        printf("Total de coelhos: %d\n", total_coelhos);
        printf("Total de ratos: %d\n", total_ratos);
        printf("Total de sapos: %d\n", total_sapos);
        printf("Percentual de coelhos: %.2f %%\n", p_coelhos);
        printf("Percentual de ratos: %.2f %%\n", p_ratos);
        printf("Percentual de sapos: %.2f %%\n", p_sapos);
    }


       
   
}
