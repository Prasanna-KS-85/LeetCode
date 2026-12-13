class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        lowest_price_sofar = prices[0]
        best_profit = 0

        for i in range(1,len(prices)):
            current_price = prices[i]

            if current_price < lowest_price_sofar:
                lowest_price_sofar = current_price
            else:
                profit_sold_today = prices[i] - lowest_price_sofar

                best_profit = max(best_profit, profit_sold_today)

        return best_profit
        