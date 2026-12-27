package Linkedlist;

import java.util.Scanner;

public class nthelement {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        // Taking array size
        int size = sc.nextInt();

        int[] arr = new int[size];

        // Taking array elements
        for (int i = 0; i < size; i++) {
            arr[i] = sc.nextInt();
        }

        // Taking N
        int n = sc.nextInt();

        // Bubble Sort
        for (int i = 0; i < size - 1; i++) {

            for (int j = 0; j < size - i - 1; j++) {

                if (arr[j] > arr[j + 1]) {

                    int temp = arr[j];
                    arr[j] = arr[j + 1];
                    arr[j + 1] = temp;
                }
            }
        }

        // Finding Nth smallest element
        System.out.println(arr[n - 1]);

        sc.close();
    }
    
}
