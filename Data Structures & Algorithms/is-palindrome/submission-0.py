class Solution:
    def isPalindrome(self, s: str) -> bool:
        res = list(s)
        i, j = 0, len(res)-1
        while i<j:
            if res[i].isalnum() and res[j].isalnum():
                if res[i].lower() != res[j].lower():
                    return False
                i+=1
                j-=1
            elif res[i].isalnum():
                j-=1
            else:
                i+=1
        return True