# part 1
def part_1(f):
    for l in f:
            ranges = l.split(",")
            answer = 0
            for r in ranges:
                begin, end = r.split("-")

                begin_int = int(begin)
                end_int = int(end)
                begin_half = begin[:(len(begin))//2]
                begin_half = 0 if begin_half == "" else int(begin_half)
                end_half = int(end[:len(end)+1//2])
                for i in range(begin_half, end_half):
                    s = str(i)
                    temp = int(s*2)

                    if end_int >= temp >= begin_int:
                        answer += temp
                    elif temp > end_int:
                        break
    return answer

# part 2

def part_2(f):
    answer = 0
    for l in f:
        ranges = l.split(",")
    
        for r in ranges:
            mp = set()
            begin, end = r.split("-")
            end_half = end[:(len(end)+1)//2]
            
            for i in range(1, int(end_half)+1):
                 for j in range(2, len(end)+1):
                    
                    if int(end) >= int(str(i)*j) >= int(begin):
                        print(str(i)*j)
                        if str(i)*j not in mp:
                            answer += int(str(i)*j)
                            mp.add(str(i)*j)
    return answer

with open("input.txt") as f:
        print(part_2(f))