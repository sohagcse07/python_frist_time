import java.util.Scanner;

public class Alternating  {
    

    public static void main ( String[] args ){

        Scanner sc = new Scanner( System.in);

        int t;

        t = sc.nextInt();

        while ( t-->0){

            int n;
            n = sc.nextInt();


            int ans = 0 ,  f1 = 1;
            while ( n-- >0){
                int x;
                x = sc.nextInt();
                ans+= x * f1;

                f1 *= -1;
            }

            System.out.println( ans );
        }
    }
};
