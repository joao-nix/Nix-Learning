public class Main { //define que a classe main pode ser acessada por outras partes do programa
    public static void main(String[] args){ //static; permite execuar o metodo sem criar um objeto da classe
        //void indica que o metodo n retorna nenhum valor
        double x = 3.0;
        double y = 4.0;
        double z - -5.0;
        double A,B,C;

        A = Math.sqrt(x); //A recebe raiz quadrada de 3
        B = Math.sqrt(y); // B recebe raiz quadrada de 4
        C = Math.sqrt(25.0); //C recebe raiz quadrada de 25
        System.out.println("Raiz quadrada de " + x + " = " + A); // raiz quadrade de 3 = A
        System.out.println("Raiz quadrada de " + y + " = " + B); // o entre + + serve pra contatenar, ou seja, juntar o primeiro mais a primeira frase e o segundo com a proxima, por isso antes do A só tem um mais e nao tem outro apos ele
        System.out.println("Raiz quadrada de 25 = " + C);

        A = Math.pow(x, y);
        B = Math.pow(x, 2.0);
        C = Math.pow(5.0, 2.0);
        System.out.println(x + " elevado a " + y + " = " + A);
        System.out.println(x + " elevado ao quadrado = " + B);
        System.out.println("5 elevado ao quadrado = " + C);

        A = Math.abs(y);
        B = Math.abs(z);
        System.out.println("Valor absoluto de " + y + " = " + A);
        System.out.println("Valor absoluto de " + z + " = " + B);

    }
}