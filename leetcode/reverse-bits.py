class Solution {
public:
    int reverseBits(int n) {

        int res = 0;

        for (int b = 0; b < 32; ++b) {
            res <<= 1;
            res += n % 2;
            n >>= 1;
        }

        return res;
    }
};