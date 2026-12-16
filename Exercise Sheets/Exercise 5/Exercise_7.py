import random

num_draws = 3
lottery = []
for week in range(num_draws):
    lottery.append(random.sample(range(1, 50), 6))

print("All draws:", lottery)

# The numbers of the k-th draw
k = 2

if 1 <= k <= len(lottery):
    print("Draw", k, ":", lottery[k - 1])
else:
    print("Invalid k. Valid values are 1 to", len(lottery))

# Absolute frequencies of all numbers from 1 to 49
freq = [0] * 50

for draw in lottery:
    for n in draw:
        freq[n] += 1

for n in range(1, 50):
    print(n, ":", freq[n])

numbers = list(range(1, 50))
numbers.sort(key=lambda n: freq[n], reverse=True)

top6 = numbers[:6]
top6.sort()

print("Six most frequent numbers:", top6)
