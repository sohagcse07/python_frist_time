
import java.util.Scanner;

public class myclass {
    

    public static void main ( String[] args ){


        int t;

        Scanner sc = new  Scanner(System.in);

        t = sc.nextInt();

        while(t-->0){

            int l , r , ans = 0;

            l = sc.nextInt();
            r = sc.nextInt();

            int num = 1 ;

            while ( l <= r ){

                l += num;
                num++;

                ans++;
            }

            System.out.println(ans);
        }

    }
}
