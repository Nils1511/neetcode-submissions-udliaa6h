class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sh = {}
        for i in range(len(s)):
            if s[i] in sh:
                sh[s[i]] += 1
            else:    
                sh[s[i]] = 1
        
        for j in range(len(t)):
            if t[j] in sh:
                sh[t[j]] -= 1
            else:
                sh[t[j]] = 1
        
        for _, value in sh.items():
            if value != 0:
                return False
        return True