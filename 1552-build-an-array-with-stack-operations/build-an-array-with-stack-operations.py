class Solution:
    def buildArray(self, target: List[int], n: int) -> List[str]:

        rList = []

        j = 0

        for i in range(1, n+1):
            rList.append("Push")

            if i == target[j]:
                j+= 1
                if j == len(target):
                    return rList

            else:
                rList.append("Pop")      
            

           



        
            



            


        