package array;

class samearray {

    public static void main(String[] args) {

        int arr1[] = {10, 6, 13, 25, 14};
        int arr2[] = {6, 25, 14, 13, 10};

        boolean same = true;

        if (arr1.length != arr2.length) {
            same = false;
        }
        else {

            for (int i = 0; i < arr1.length; i++) {

                if (arr1[i] != arr2[i]) {
                    same = false;
                    break;
                }
            }
        }

        if (same) {
            System.out.println("Arrays are same");
        }
        else {
            System.out.println("Arrays are not same");
        }
    }
}