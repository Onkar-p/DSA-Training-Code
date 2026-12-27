// infosys , accenture 

package stack;

import java.util.Scanner;
import java.util.Stack;

public class nextgreater {

    public static void main(String[] args) {

        Stack<Integer> s = new Stack<>();
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int j = sc.nextInt();
        int i;
        int a[] = new int[n];
        int ans[] = new int[n];

        for (i = 0; i < n; i++) {
            a[i] = sc.nextInt();

        }
        for (int x : ans) 
        {
             Stack<Integer> S = new Stack<>();

             for(i = n-1 ; i >=0 ; i--){
                while(!S.empty() && S.peek() <= a[i] )
                    {
                        S.pop();

                }
                ans[i] = s.empty() ? -1 : s .peek();
                S.push(a[i]);
             }
        }

    }

}
