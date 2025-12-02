import unittest
def prob1() -> int:
    num = 50
    num2 = 0
    with open ("test.txt", "r") as file:
        for line in file:
            line = line.strip()
            if num == 0:
                    num2 += 1
            if line[0] == "R":
                num += int(line[1:])
                while num > 99:
                    if num == 0:
                        num2 += 1
                    num = num - 100
                    
            else:
                num -= int(line[1:])
                while num < 0:
                    if num == 0:
                        num2 += 1
                    num = 100 + num
    if num == 0:
        num2 +=1
    return num2
if __name__ == '__main__':
    print(prob1())
    unittest.main()