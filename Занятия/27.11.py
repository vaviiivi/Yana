class Solution(object):
    def strStr(self, haystack, needle):
        flag=-1
        for i in range(len(haystack)):
            if haystack[i:i+len(needle)]==needle:
                flag=i
                break
        return flag