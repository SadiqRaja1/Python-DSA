import re
class Solution :
    
    def isPalindrome (self, s : str) -> bool :
        s = s.lower()
        s = s.replace(" ", "")
        s = re.sub(r'[^a-zA-Z0-9]', "", s);
        print(s)
    
        start = 0
        end = len(s)-1

        while start < end :
            if s[start] != s[end] :
                return False
        
            start +=1
            end -=1

        return True
    
if __name__ == "__main__" :
    s = "Was it a car or a cat I saw?"
    obj = Solution();
    print (f"Is string \"{s}\" is Anagram :" + str(obj.isPalindrome(s)))


