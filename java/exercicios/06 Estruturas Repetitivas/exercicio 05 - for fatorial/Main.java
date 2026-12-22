// Exercicio 05 (for): fatorial com loop decrescente
import java.util.Scanner;
import java.util.Locale;

public class Main {

    public static void main(String[] args) {
        
        Locale.setDefault(Locale.US);
        Scanner sc = new Scanner(System.in);

        int N = sc.nextInt();
        int fatorial = 1;

        for (int i = N; i>0; i--){
            fatorial *= i;
            
        }
        System.out.println(fatorial);
        sc.close();
    }
}
