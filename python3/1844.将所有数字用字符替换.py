#
# @lc app=leetcode.cn id=1844 lang=python3
#
# [1844] 将所有数字用字符替换
#

# @lc code=start
class Solution:
    def replaceDigits(self, s: str) -> str:
        def shift(c:str, x:int):
            return chr(ord(c) + x)
        s = list(s)
        for i in range(len(s)):
            if i % 2 != 0:
                s[i] = shift(s[i-1], int(s[i]))
        return "".join(s)
        
# @lc code=end

if __name__ == '__main__':
    res = Solution().replaceDigits('a1c1e1')
