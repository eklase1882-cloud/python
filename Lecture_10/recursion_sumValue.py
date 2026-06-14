#Code10-3.py 10부터 1까지의 합계를 재귀 호출로 구현
def addNumber(num):
    if num <= 1:
        return 1
    return num + addNumber(num-1)

print(addNumber(10))

# sumValue.py 와 같은 코드.