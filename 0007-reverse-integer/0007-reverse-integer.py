class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        INT_MAX = 2**31 - 1  # 2147483647
        INT_MIN = -2**31     # -2147483648
        
        res = 0
        sign = -1 if x < 0 else 1
        x = abs(x)
        
        while x != 0:
            digit = x % 10
            x //= 10
            
            # Check overflow before pushing the digit
            if res > (INT_MAX - digit) // 10:
                return 0
                
            res = res * 10 + digit
            
        result = sign * res
        return result if INT_MIN <= result <= INT_MAX else 0