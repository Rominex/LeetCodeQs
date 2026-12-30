class Solution {
    public int reverse(int x) {
        int sign=1;
        if(x < 0)
        {
            x*=-1;
            sign=-1;
        }

        int reverse=0;
        for(int i=x;i>0;i/=10)
        {
            int a=i%10;
            if (reverse > (Integer.MAX_VALUE - a) / 10)
                return 0;
            if(a > 0 || reverse > 0)
            {
                reverse*=10;
                reverse+=a;
            }
          
        }

        reverse*=sign;

        return reverse;
    }
}