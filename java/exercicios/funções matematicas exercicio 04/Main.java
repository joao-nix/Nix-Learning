//Fazer um programa que leia o número de um funcionário, seu número de horas trabalhadas, o valor que recebe por
//hora e calcula o salário desse funcionário. A seguir, mostre o número e o salário do funcionário, com duas casas
//decimais.

import java.util.Locale;
import java.util.Scanner;
public class Main {
    public static void main(String[] args){

        Locale.setDefault(Locale.US);
        Scanner sc = new Scanner(System.in);

        int number = sc.nextInt();
        int horas_trab = sc.nextInt();
        double sal_hora = sc.nextDouble();
        double salario = horas_trab * sal_hora;

        System.out.println("NUMBER = " + number);
        System.out.printf("SALARY = U$ %.2f%n", salario);

        sc.close();
    }
}