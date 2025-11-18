import random
import math

def main():

    inside = 0
    outside = 0
    n = 12313

    for _ in range(n):

        x = random.uniform(0, 2)
        y = random.uniform(0, 2)

        distance_vector = (x-1, y-1)

        distance_module = math.hypot(distance_vector[0], distance_vector[1])
        
        if distance_module < 1:
            inside+=1
        else:
            outside+=1

    print(4*(inside/n))

if __name__ == "__main__":
    main()