### 스택이 비었는지 확인하는 함수
## 데이터 추출 과정
# top 값이 -1 이라면 스택은 비어 있는 상태

def isStackEmpty():
    global SIZE,stack,top
    if (top == -1):
        return True
    else:
        return False
    
SIZE = 5
stack = [None for _ in range(SIZE)]
top = -1

print("스택이 비었는지 여부 ==>",isStackEmpty())