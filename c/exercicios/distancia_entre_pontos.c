#include <stdio.h>
#include <math.h>


float CalcularDistancia(float x1,float y1,float x2,float y2){
    float distancia;
    distancia = sqrtf(powf(x2-x1, 2)+ powf(y2-y1, 2));
    return distancia;
}


int main(){
    float x1, x2, y1, y2;
    float ResDistancia;

    scanf("%f %f %f %f", &x1, &y1, &x2, &y2);

    ResDistancia = CalcularDistancia(x1,y1,x2,y2);
    printf("Distancia = %.2f\n", ResDistancia);

    return 0;

}