public class AlphaHourglass34 {
    public static void main(String[] args) {
        char n = 'F';
        for (char i = n; i >= 'A'; i--) {

            for (char j = 'A'; j <= i; j++) {
                System.out.print(j + " ");
            }
            System.out.println();
        }
        for (char i = 'B'; i <= n; i++) {

            for (char j = 'A'; j <= i; j++) {
                System.out.print(j + " ");
            }
            System.out.println();
        }
    }
}