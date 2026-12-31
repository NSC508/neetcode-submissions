class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = ''.join(char for char in s if char.isalnum())
        normalized = cleaned.lower().replace(' ', '')
        if len(normalized) == 0:
            return True
        l = 0
        r = len(normalized) - 1
        while l < r:
            if normalized[l] != normalized[r]:
                print(l)
                print(r)
                print(normalized[l])
                print(normalized[r])
                return False
            l += 1
            r -= 1
        return normalized[l] == normalized[r]