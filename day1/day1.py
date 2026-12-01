# part 1
with open("input.txt") as f:
    dial = 50
    count = 0
    for l in f:
        dir, val = l[0], int(l[1:])
        if dir == 'L':
            dial -= val
        else:
            dial += val

        dial = dial%100
        if dial == 0: count += 1
    #print(count)

# part 2
with open("input.txt") as f:
    dial = 50
    count = 0
    for l in f:
        dir, val = l[0], int(l[1:])

        count += val//100
        val = val%100

        temp = dial
        if dir == 'L':
            dial -= val
         
        else:
            dial += val

        if dial%100 == 0 or dial*temp < 0 or dial > 100: count += 1
        dial = dial%100

    print(count)
