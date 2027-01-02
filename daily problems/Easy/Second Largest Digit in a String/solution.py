class Solution:
    def secondHighest(self, s: str) -> int:
        numeric=[int(char) for char in s if char.isdigit()]
        unique_num=sorted(set(numeric),reverse=True)
        if(len(unique_num)>1):
            return(unique_num[1])
        return -1

