import java.util.Scanner;

public class TwoNumberMult {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        int numberOne = scanner.nextInt();
        int numberTwo = scanner.nextInt();
        scanner.close();
        System.out.println(numberOne * numberTwo);
    }
}
