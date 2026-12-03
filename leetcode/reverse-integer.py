class Solution {
public:
    int reverse(int x) {

        int res = 0;
        const int MAX = INT_MAX / 10;
        const int MIN = INT_MIN / 10;

        while (x > 9 || x < -9) {
            res = 10*res + x % 10;
            x /= 10;
        }

        if (res > MAX || res < MIN ||
           (res == MAX && x > INT_MAX % 10) ||
           (res == MIN && x < INT_MIN % 10)) return 0;
        
        return res * 10 + x;
    }
};