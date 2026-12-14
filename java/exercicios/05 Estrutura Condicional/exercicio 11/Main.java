import java.util.Locale;
import java.util.Scanner;

public class Main {

    public static  void main(String[] args){

        Locale.setDefault(Locale.US);
        Scanner sc = new Scanner(System.in);

        //jeito normal
        double preco = 50.0;
        double desconto;
        if (preco < 20.0) {
            desconto = preco * 0.1;
        }
        else{
            desconto = preco * 0.05;
        }

        // usando condicional ternaria
        double preco_2 = 50.0;
        double desconto_2 = (preco_2 < 20.0) ? preco_2 * 0.1 : preco_2 * 0.05;

        System.out.println(desconto);
        System.out.println(desconto_2);
        
        sc.close();
    }
}
