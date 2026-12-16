public class Numberstarsq32 {
    public static void main(String[] args) {
        int n = 4;
        for (int i = n - 1; i >= 0; i--) {
            int start = i * n + 1;
            for (int j = 0; j < n; j++) {
                if (j > 0) {
                    System.out.print("*");
                }
                System.out.print(start + j);
            }
            System.out.println();
        }
    }
}