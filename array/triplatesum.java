package array;

public class triplatesum {


public static void main(String[] args) {
    

 int[] arr = {2, 4, 1, 7, 5, 3};
    int target = 10 ; 

    for(int i =0 ; i < arr.length ; i++)
    {

    for(int j = i+1 ; j < arr.length ; j++)
        {

        for(int k = j+1 ; k < arr.length ; k++)
            {
                if (arr[i] + arr[j] + arr[k] == target)
                {
                     System.out.println(
                            arr[i] + " " + arr[j] + " " + arr[k]
                        );
                }
}
}
}
    
}
}
