class Solution(object):
      def convert(self, s, numRows):
          """
          :type s: str
          :type numRows: int
          :rtype: str
          """
          if numRows == 1 or numRows >= len(s):
              return s

          # The cycle length: down + up (excluding endpoints)
          cycle = 2 * numRows - 2

          result = []
          for row in range(numRows):
              for i in range(row, len(s), cycle):
                  result.append(s[i])
                  # For middle rows, add the character from the 'up' diagonal
                  if row != 0 and row != numRows - 1:
                      diag_idx = i + cycle - 2 * row
                      if diag_idx < len(s):
                          result.append(s[diag_idx])

          return ''.join(result)