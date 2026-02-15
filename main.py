import scipy.stats as stats

# Value of interest
x = 3  # Change this to any number of heads you want

# Sample size (number of trials)
n = 10  # Change this to the number of coin tosses

# Probability of getting exactly x heads (binomial probability)
prob_1 = stats.binom.pmf(x, n, 0.5)
print(f"Probability of getting exactly {x} heads: {prob_1:.4f}")

# Probability of getting more than 2 heads
# Equivalent to 1 - P(0 or 1 or 2 heads)
prob_2 = 1 - (stats.binom.pmf(0, n, 0.5) +
              stats.binom.pmf(1, n, 0.5) +
              stats.binom.pmf(2, n, 0.5))

print(f"Probability of getting more than 2 heads: {prob_2:.4f}")
