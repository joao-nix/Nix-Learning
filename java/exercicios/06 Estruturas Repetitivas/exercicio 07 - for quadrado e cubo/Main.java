// Exercicio 07 (for): numero, quadrado e cubo de 1 ate N
import java.util.Scanner;
import java.util.Locale;

public class Main {

    public static void main(String[] args) {
        
        Locale.setDefault(Locale.US);
        Scanner sc = new Scanner(System.in);

        int N = sc.nextInt();

        for (int i = 1; i<=N; i++){
            int quadrado = i*i;
            int cubo = quadrado * i;
            System.out.println(i + " " + quadrado + " " + cubo);
            
        }
        sc.close();
    }
}
