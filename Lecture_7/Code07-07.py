### 큐에서 front+1 위치의 데이터를 확인하는 함수
## 추출된 데이터를 큐에 그대로 두고 확인만 하는 것: peek

def isQueueEmpty():
    global SIZE, queue, front, rear 
    if (front==rear):
        return True
    else:
        return False
    
def peek():
    global SIZE, queue, front, rear
    if (isQueueEmpty()):
        print("큐가 비었습니다.")
        return None
    return queue[front+1]

SIZE = 5
queue = ["화사","솔라","문별",None,None]
front = -1
rear = 2

print(queue)
retData = peek()
print("다음에 추출될 데이터 확인-->",retData)
print(queue)
        