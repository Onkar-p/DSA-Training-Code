package simple;
import java.util.Scanner;

public class specialchar {

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a string: ");
        String str = sc.nextLine();

        String special = "";
        String normal = "";

        for (int i = 0; i < str.length(); i++) {

            char ch = str.charAt(i);

            if (!Character.isLetterOrDigit(ch)) {
                special += ch;
            } else {
                normal += ch;
            }
        }

        String result = special + normal;

        System.out.println("Output: " + result);

        sc.close();
    }
}