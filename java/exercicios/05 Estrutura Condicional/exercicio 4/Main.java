//Leia a hora inicial e a hora final de um jogo. A seguir calcule a duração do jogo, sabendo que o mesmo pode
//começar em um dia e terminar em outro, tendo uma duração mínima de 1 hora e máxima de 24 horas.

import java.util.Locale;
import java.util.Scanner;

public class Main {
    public static void main(String[] args){
        Locale.setDefault(Locale.US);
        Scanner sc = new Scanner(System.in);

        //hora inicial e final
        int hinicial = sc.nextInt();
        int hfinal = sc.nextInt();
        int duracao;

        //duração
        if(hfinal > hinicial){
            duracao = hfinal - hinicial;
        }
        else{
            duracao = 24 - hinicial + hfinal;
        }

        System.out.println("O JOGO DUROU " + duracao + " HORA(S)");
    }
}