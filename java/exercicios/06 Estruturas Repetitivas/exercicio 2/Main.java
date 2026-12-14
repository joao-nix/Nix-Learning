import java.util.Locale;
import java.util.Scanner;

public class Main {

    public static  void main(String[] args){

        Locale.setDefault(Locale.US);
        Scanner sc = new Scanner(System.in);

        int x = sc.nextInt();

        String tipo;
        int alcool=0, gasolina=0, diesel = 0;

        while (x != 4) {
            switch (x) {
                case 1:
                    tipo = "Alcool";
                    alcool += 1;
                    break;
                case 2:
                    tipo = "Gasolina";
                    gasolina += 1;
                    break;
                case 3:
                    tipo = "Diesel";
                    diesel += 1;
                    break;
            }
            x = sc.nextInt();
        }

        System.out.println("Muito Obrigado");
        System.out.println("Alcool: " + alcool);
        System.out.println("Gasolina: " + gasolina);
        System.out.println("Diesel: " + diesel);

        sc.close();
    }
}
