import time

# ----------------------------
# Tower state for simulation
# ----------------------------
towers = {
    "A": [3, 2, 1],  # bottom -> top
    "B": [],
    "C": []
}

t_ascii = """  
           |       |        |
disk 1:    =       |        |    
disk 2:   ===      |        |    
disk 3:  =====     |        |    
        ----------------------
Poles:     A       B        C
"""

def print_towers():
    print("\nCurrent Towers")
    print("A:", towers["A"])
    print("B:", towers["B"])
    print("C:", towers["C"])
    print("-" * 25)


# ----------------------------
# Recursive solution
# ----------------------------

counter = 0


def hanoi(n, source, target, spare):
    if n == 1:
        move_disk(source, target)
    else:    
        hanoi(n-1, source, spare, target)
        move_disk(source, target)
        hanoi(n-1, spare, target, source)


def move_disk(fp, tp):
    
    global counter
    counter += 1
    disk = towers[fp].pop()
    towers[tp].append(disk)

    print(f"Move disk {disk} from {fp} to {tp}")
    print_towers()

    time.sleep(1)   # pause so students can watch


# ----------------------------
# Run simulation
# ----------------------------
print("Initial State")
print(t_ascii)
print_towers()

numDisk = 3
hanoi(numDisk, "A", "B", "C")

print("Finished!")
print(f"Number of moves: {counter} (2^{numDisk}-1 = {2**numDisk -1})")