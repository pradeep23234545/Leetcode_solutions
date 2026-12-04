class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        # Negative numbers are never palindromes.
        # Numbers ending in 0 are only palindromes if the number is 0 itself.
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        
        reverted_half = 0
        while x > reverted_half:
            reverted_half = reverted_half * 10 + x % 10
            x //= 10
            
        # When the length is odd, drop the middle digit via reverted_half // 10
        # Example: x = 12321 -> loop ends at x = 12, reverted_half = 123
        return x == reverted_half or x == reverted_half // 10