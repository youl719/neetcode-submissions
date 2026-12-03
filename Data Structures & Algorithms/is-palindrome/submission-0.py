class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = "".join(char.lower() for char in s if char.isalnum())
        for i in range(0, len(cleaned)//2):
            pointer_1 = i
            pointer_2 = len(cleaned)-1-i
            if cleaned[pointer_1] != cleaned[pointer_2]:
                return False
        return True

        