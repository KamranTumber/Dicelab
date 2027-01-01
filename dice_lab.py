

import random
import statistics

import matplotlib.pyplot as plt

DICE_COUNTS = [1, 2, 10, 50,]
TRIALS = 10_000


# Step 1: roll n dice and return their average
def average_roll(n):
    total = 0
    for _ in range(n):
        total += random.randint(1, 6)
    return total / n if n > 0 else 0

# Step 2: call average_roll(n) once per trial and return a list of the results
def run_experiment(n, trials):
    results = []
    for i in range(trials):
        results.append(average_roll(n))
    return results


# Step 3: for each number in DICE_COUNTS, print the mean and the spread (stdev)
def print_stats():
    for n in DICE_COUNTS:
        results = run_experiment(n, TRIALS)
        mean = statistics.mean(results)
        stdev = statistics.stdev(results)
        print(f"n={n}: mean={mean:.2f}, stdev={stdev:.2f}")


# Step 4: draw four histograms in one picture and save it as dice_lab.png
def draw_charts():
    fig, axs = plt.subplots(2, 2, figsize=(10, 8))
    axs = axs.flatten()

    for i, n in enumerate(DICE_COUNTS):
        results = run_experiment(n, TRIALS)
        edges = [(k - 0.5) / n for k in range(n, 6 * n + 2)]
        axs[i].hist(results, edges, alpha=0.7, color='blue')
        axs[i].set_title(f'n={n}')
        axs[i].set_xlabel('Average Roll')
        axs[i].set_ylabel('Frequency')

    plt.tight_layout()
    plt.savefig('dice_lab.png')
    plt.show()

if __name__ == "__main__":
    print_stats()
    draw_charts()  
