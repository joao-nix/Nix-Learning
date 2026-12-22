// Exercicio 02 (for): contar valores dentro e fora do intervalo [10,20]
import java.util.Scanner;

public class Main {

    public static void main(String[] args) {
        
        Scanner sc = new Scanner(System.in);

        int N = sc.nextInt();

        int in = 0;
        int out = 0;

        for (int i = 0; i<N; i++){
            int x = sc.nextInt();
            if (x <21 && x > 9){
                in++;
            }
            else{
                out++;
            }
        }

        System.out.println(in + " in");
        System.out.println(out + " out");


        sc.close();
    }
}
