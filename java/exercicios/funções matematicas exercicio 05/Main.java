//Fazer um programa para ler o código de uma peça 1, o número de peças 1, o valor unitário de cada peça 1, o
//código de uma peça 2, o número de peças 2 e o valor unitário de cada peça 2. Calcule e mostre o valor a ser pago

import java.util.Locale;
import java.util.Scanner;

public class Main {
    public static void main(String[] args){
        Locale.setDefault(Locale.US);
        Scanner sc = new Scanner(System.in);

        //peça um
        int cod_um = sc.nextInt();
        int num_um = sc.nextInt();
        double valor_um = sc.nextDouble();
        double total_um = num_um * valor_um;

        //peça dois
        int cod_dois = sc.nextInt();
        int num_dois = sc.nextInt();
        double valor_dois = sc.nextDouble();
        double total_dois = num_dois * valor_dois;

        //total
        double valor_pagar = total_um + total_dois;
        System.out.printf("Valor a Pagar: R$ %.2f%n", valor_pagar);
    }
}