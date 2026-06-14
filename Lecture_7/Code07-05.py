### 큐가 비었는지 체크하는 함수
## 데이터 추출 과정 >> front와 rear 의 값이 같다면 큐가 비어있는 상태

def isQueueEmpty():
    global SIZE, queue, front, rear
    if front == rear:
        return True
    else:
        return False
    
SIZE = 5
queue = [None for _ in range(SIZE)]
front = rear = -1

print("큐가 비었는지 여부 ==>",isQueueEmpty())
