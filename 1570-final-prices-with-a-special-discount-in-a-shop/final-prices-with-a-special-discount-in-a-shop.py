class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:


        res = []

        for i in range(len(prices)):

            j = i + 1

            discount = 0

            while j < len(prices):

                if prices[j] <= prices[i]:
                    discount = prices[j]
                    break

                j += 1

            final_price = prices[i] - discount

            res.append(final_price)

        return res
        