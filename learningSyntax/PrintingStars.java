//Create a Java class that reads the user input (an integer number) 
//and then prints a line of *s (as long as the number the user picked). The class should be called "StarLine."
import java.util.Scanner;

public class PrintingStars {
    public static void main(String[] args){
        Scanner scanner = new Scanner(System.in);
        int number = scanner.nextInt();
        scanner.close();

        String star = "*";
        String stars = "";
        int i = 0;

        while (i != number) {
            stars = star + stars;
            i += 1;
        }
        
        System.out.println(stars);
    }
}