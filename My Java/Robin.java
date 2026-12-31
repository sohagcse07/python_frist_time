import java.util.Scanner;

public class Robin {
    
    public static void main( String[] args){


        Scanner sc = new Scanner(System.in);


        int t;

        t = sc.nextInt();

        while (t-->0){

            int n , k;

            n = sc.nextInt(); k = sc.nextInt();

            int[] a = new int[n];
            

            for (int i=1; i<=n; i++ ){

                a[i] = sc.nextInt();
            }

            bool r = 0 , cnt = 0;

            for (int i=1; i<=n; i++ ){

                if ( a[i]==0 and r ){
                    r--;
                    cnt++;
                }
                else if (a[i] >= k ){

                    r+=a[i];
                }
            }
        }


    }
}
