

package stack;

import java.util.Scanner;

public class forwardsum {

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.println("Enter number of elements:");
        int n = sc.nextInt();

        int arr[] = new int[n];
        int sum = 0;
        int mul = 1 ;

        for (int i = 0; i < n; i++) {
            arr[i] = sc.nextInt();
            sum += arr[i];
            mul *= arr[i];
            
        }
        System.err.println("AVG:"+sum);
        int curr_sum = sum;

        for (int i = 0; i < n; i++) {

            curr_sum -= arr[i];

            System.out.println(curr_sum);
        }

        System.err.println("\n Forward MUltiplication");
        int curr_mul = 1 ;

        for (int i = 0; i < n; i++) {

            curr_mul *= arr[i];

            System.out.println(curr_mul);
        }


        System.err.println("\n Forward Division");
        int curr_div = 1 ;

        for (int i = 0; i < n; i++) {

            curr_div /= arr[i];

            System.out.println(curr_mul);
        }

        sc.close();
    }
}