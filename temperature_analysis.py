
import numpy as np
import time

celsius = np.array([22,25,28,24,26])
fahrenheit = celsius * 1.8 + 32

print(f'Celsius  : {celsius}')
print(f'fahrenheit  :{fahrenheit}')

average_fahrenheit = np.mean(fahrenheit)

print(f'average_fahrenheit  : {average_fahrenheit}\n')

scores= np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])

print(f'Shape : {scores.shape}')
print(f'Total  elements :{len(scores)}')
print(f'Heighest score : {scores.max()}')
print(f'Lowest score : {scores.min()}')
print(f'Range : {len(np.arange(76,95))}\n')


start_time = time.perf_counter()
numbers = np.arange(1,50001)
end_time = time.perf_counter()
total_time = end_time - start_time

list_start_time = time.perf_counter()
numbers1 =list(range(1, 50001))
list_end_time = time.perf_counter()
list_total_time = list_end_time - list_start_time
total_sum = sum(numbers1)
speed = total_time / list_total_time

print(f'Numpy sum: {numbers.sum()}')
print(f'Python sum: {total_sum}')
print(f'Numpt time: {total_time:.4f}')
print(f'Python time: {list_total_time:.4f}')
print(f'Numpy is :{speed:.5f}X faster ')