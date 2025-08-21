def candy(rating):
    n = len(rating)
    candies = [1] * n
    
    # left to right
    for i in range(1,n):
        if rating[i] > rating[i-1]:
            candies[i] = candies[i-1] + 1
            
    # right to left
    for i in range(n-2, -1,-1):
        if rating[i] > rating[i+1]:
            candies[i] = max(candies[i], candies[i+1] + 1)

    return sum(candies)
    
print(candy([1,0,2]))
    