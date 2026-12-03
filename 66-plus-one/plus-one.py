class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        string=''
        for i in range(len(digits)):
            string+=str(digits[i])
        string=int(string)+1
        return list(map(int,str(string)))
    

        