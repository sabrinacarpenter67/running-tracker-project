import time
import math

n = 5

print("My Running Lap Tracker")
print("Number of laps: ", n)

start_time = time.perf_counter_ns()
#uses the given formula to calculate in one step
points = n*(n+1)//2
end_time = time.perf_counter_ns()
print("The formula returned: ", points)
formula_time = math.trunc(end_time - start_time)
print("The formula took ", formula_time, "nanoseconds.")
print("The formula's time complexity, because there's only one step, is O(1)")

start_time2 = time.perf_counter_ns()
#sets points at zero and then adds each lap, 
#using the lap number to add onto the points
points = 0
m = 0
for laps in range(1, n + 1):
    points += m
    m += 1
end_time2 = time.perf_counter_ns()
loop_time = math.trunc(end_time2 - start_time2)
print("The loop returned: ", points)
print("The loop took", m, "steps.")
print("The formula took ", loop_time, "nanoseconds.")
print("The formula's time complexity, because the loop scales with n, is O(n)")

start_time3 = time.perf_counter_ns()
#uses two for loops; one for the laps
#and one for the points
points = 0
m = 0
for lap in range(1, n + 1):
    for point in range(1, lap + 1):
        points += 1
        m += 1
end_time3 = time.perf_counter_ns()
loop2_time = math.trunc(end_time3 - start_time3)
print("The loop returned: ", points)
print("The loop took", m, "steps.")
print("The formula took ", loop2_time, "nanoseconds.")
print("The formula's time complexity, because there are two loops, is O(n^2)")

print("All three methods have the same space complexity of O(1).")
print("The formula method has the least time complexity, making it the most efficient choice.")