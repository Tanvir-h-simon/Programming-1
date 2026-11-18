width = 2.5
distance = 0.0
jump = 1.0
jumps = 0

# Keep jumping while the frog has not arrived and the next jump still changes the distance
while distance < width and distance + jump > distance:
    distance = distance + jump
    jumps = jumps + 1
    print(jumps, distance)
    jump = jump / 2

if distance >= width:
    print("The frog reaches the other side after", jumps, "jumps.")
else:
    print("The frog does NOT reach the other side.")
    print("After", jumps, "jumps it is stuck at", distance, "meters.")
