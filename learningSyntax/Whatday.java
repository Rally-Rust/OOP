import java.util.Scanner;

public class Whatday {
    public static void main(String[] args){
        Scanner scanner = new Scanner(System.in);
        String weekday = scanner.next();
        scanner.close();
        weekday = "Friday";

        if (weekday == "monday"){
            System.out.println("Start of the work week");
        }
        else if (weekday == "Friday"){
            System.out.println("Last day of the work week");
        }
        else if (weekday == "Sunday" || weekday == "saturday"){
            System.err.println("weekend!!!!");
        }
        else {
            System.out.println("Mid week");
        }
    }
}
