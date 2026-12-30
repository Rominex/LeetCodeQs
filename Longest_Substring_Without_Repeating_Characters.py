class Solution(object):
    def lengthOfLongestSubstring(self, s):
        if len(s) < 2:
            return len(s)
        start=0
        end=0
        charMap={}
        longest_substring=1
        
        for i in range(len(s)):
            end=i
            if s[i] in charMap.keys() and start<= charMap[s[i]] <= end:
                start=charMap[s[i]]+1
                charMap[s[i]]=i
            else:
                charMap[s[i]]=i
            if end-start+1 > longest_substring:
                longest_substring=end-start+1
        return longest_substring