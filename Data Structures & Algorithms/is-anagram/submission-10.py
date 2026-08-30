class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # check s and t same length
        # construct hashmaps
        # check via get that they have the same number of elements appearing
        # for efficiency can use Counter method (to count number of letters in each word) or sorted (both need equalities)

        if len(s) != len(t):
            return False
        
        countS, countT = {}, {}

        for i in range(len(s)): # YOU HAVE TO CONSTRUCT BOTH HASHMAPS
            countS[s[i]] = 1 + countS.get(s[i], 0) # At this element, add one more to this checked character OR create the key for it. 
            countT[t[i]] = 1 + countT.get(t[i], 0)
        
        for c in countS:
            if countS[c] != countT.get(c, 0): # Why use .get here?
            # if at this index of the dict of s != to a key that may or may not exist yet at t, then return false. 
                return False
        return True


        
        