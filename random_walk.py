
import numpy as np
import matplotlib.pyplot as plt

all_walks = []
final_stat = 0
x = 500
for i in range(x) :
    random_walk = [0]
    for y in range(100) :
        step = random_walk[-1]
        dice = np.random.randint(1,7)
        if dice <= 2:
            step = max(0, step - 1)
        elif dice <= 5:
            step = step + 1
        else:
            step = step + np.random.randint(1,7)
        if np.random.rand() <= 0.001 :
            step = 0
        random_walk.append(step)
    if random_walk[-1] >= 60:
        final_stat += +1
    else:
        pass
    all_walks.append(random_walk)
final_stat = float(final_stat /500)* 100

np_aw_t = np.transpose(np.array(all_walks))


ends = np_aw_t[-1]

plt.figure(1)


random_index = np.random.choice(500, size=35, replace=False)


plt.plot(np_aw_t[:, random_index])

plt.title("20 randoms progressiv evolutions")


plt.figure(2)
plt.hist(ends)
plt.title("Final Distribution")

plt.show()
print(f"the probability that you reach at least 60 step is approximately: {final_stat:.1f}%")

