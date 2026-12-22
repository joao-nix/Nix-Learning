// Exercicio 03 (for): media ponderada com pesos 2, 3 e 5
import java.util.Scanner;
import java.util.Locale;

public class Main {

    public static void main(String[] args) {
        
        Locale.setDefault(Locale.US);
        Scanner sc = new Scanner(System.in);

        int N = sc.nextInt();

        double media = 0;

        for (int i = 0; i<N; i++){
            double n1 = sc.nextDouble();
            double n2 = sc.nextDouble();
            double n3 = sc.nextDouble();
            media = ((n1 * 2) + (n2 * 3) + (n3 * 5)) / 10;
            System.out.printf("%.1f%n", media);
            
        }

        sc.close();
    }
}
