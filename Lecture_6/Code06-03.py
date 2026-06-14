### 스택이 꽉 찼는지 확인하는 함수
## 데이터 삽입 과정
# top 값이 '스택 크기-1'과 같다면 스택이 꽉 찬 상태

def isStackFull():
    global SIZE,stack,top
    if (top >= SIZE-1):
        return True
    else:
        return False
    
SIZE = 5
stack = ["커피","녹차","꿀물",None,None]
top = 4

print("스택이 꽉 찼는지 여부 ==>",isStackFull())

