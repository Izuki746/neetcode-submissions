import re

class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_text = re.sub(r'[^a-zA-Z0-9]', '', s)
        rev = clean_text[::-1]
        if clean_text.lower() == rev.lower():
            return True
        return False