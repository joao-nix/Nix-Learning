#include <stdio.h>

//dist total, duraçao, velocidadae, maiorMediaVelocidade
//versao sem função

int main(){
    int N;
    while (scanf("%d",&N) != EOF) {
        int tempoRecord, DistanciaRecord;
        for (int i = 1; i <= N; i++){
            int ti, di;
            scanf("%d %d", &ti, &di);

            //fazer o primeiro dia ser recorde pra usar ele de comparação com os proximos dias
            if (i==1){
                printf("%d\n", i);
                tempoRecord = ti;
                DistanciaRecord = di;
            }
            else{
                //multiplicação cruzada pra eviar ter q usar o float 
                if (di * tempoRecord > DistanciaRecord * ti){
                    printf("%d\n", i);
                    tempoRecord = ti;
                    DistanciaRecord = di;
                }
            }
        }
    
    }
    return 0;
}