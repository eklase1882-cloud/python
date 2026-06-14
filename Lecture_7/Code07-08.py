### 큐 작동을 위한 통합 코드

## 함수 선언 부분
def isQueueFull():
    global SIZE, queue, front, rear
    if (rear == SIZE -1):
        return True
    else:
        return False
    
def isQueueEmpty():
    global SIZE, queue, front, rear
    if (front ==rear):
        return True
    else:
        return False
    
def enQueue(data):
    global SIZE, queue, front, rear
    if (isQueueFull()):
        print("큐가 꽉 찼습니다.")
        return
    rear += 1
    queue[rear] = data
    
def deQueue():
    global SIZE, queue, front ,rear
    if(isQueueEmpty()):
        print("큐가 비었습니다.")
        return None
    front += 1
    data = queue[front]
    queue[front] = None
    return data

def peek():
    if(isQueueEmpty()):
        print("큐가 비었습니다.")
        return None
    return queue[front+1]

## 전역 변수 선언 부분
SIZE = int(input("큐 크기를 입력하세요.==>"))
queue = [None for _ in range(SIZE)]
front = rear = -1

## 메인 코드 부분
if __name__ == "__main__":
    select = input("삽입(I)/추출(D)/확인(P) 중 하나를 선택하세요.==>")
    
    while (select != 'X' and select != 'x'):
        if select == 'I' or select == 'i':
            data = input("추가할 데이터 입력==>")
            enQueue(data)
            print(queue)
        elif select == 'D' or select == 'd':
            retData = deQueue()
            print("추출된 데이터 -->",retData)
            print(queue)
        elif select == 'P' or select == 'p':
            retData = peek()
            print("다음에 추출될 데이터 확인 -->",retData)
            print(queue)
        else:
            print("입력이 잘못되었습니다. 다시 입력해주세요.")
        
        select = input("삽입(I)/추출(D)/확인(P) 중 하나를 선택하세요.==>")  
        
        
print("프로그램 종료!")