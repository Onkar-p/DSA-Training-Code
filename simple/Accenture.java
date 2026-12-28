package simple;
import java.util.Scanner;

public class Accenture {

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        int p1 = sc.nextInt();
        int p2 = sc.nextInt();
        int p3 = sc.nextInt();
        int q = sc.nextInt();
        int e = sc.nextInt();
        int r = sc.nextInt();

    
        int x = (e - r - p1 - p2 - p3 + 2 * q) / 3;

        int solved_first = x + p1 + p3 - q;

        int solved_exactly_one = 3 * x;

        System.out.println(solved_first);
        System.out.println(solved_exactly_one);

        sc.close();
    }
}