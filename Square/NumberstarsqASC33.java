public class NumberstarsqASC33 {
    public static void main(String[] args) {
        int[] arr = {1, 9, 5, 13};
        int n = 4;
        for (int i = 0; i < arr.length; i++) {
            for (int j = 0; j < n; j++) {
                if (j > 0) {
                    System.out.print("*");
                }
                System.out.print(arr[i] + j);
            }
            System.out.println();
        }
    }
}