#part1

def part_1(f):
    answer = 0
    for l in f:
        l = l.strip()
        max1, max2= -1, -1
        for i in range(len(l)-1):
            if int(l[i]) > max1:
                max1 = int(l[i])
                max2 = -1
                for j in range(i+1, len(l)):
                    if int(l[j]) >= max2:
                        max2 = int(l[j])
      
        answer += max1*10 + max2
    return answer

#part2
def part_2(f):

    final = 0
    for l in f:
        l = l.strip()

        answer = ""
        countDown = 12
        left = -1
        while countDown:
            max = -1
            for i in range(left+1, len(l)-countDown+1):
                if int(l[i]) > max:
                    left = i
                    max = int(l[i])
            
            answer += str(max)
            countDown -= 1

        print(answer)
        final += int(answer)
    return final



with open("input.txt") as f:
    print(part_2(f))
    
            
