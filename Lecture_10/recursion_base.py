# 재귀 호출 함수 기본 (반환 조건 추가)
# Code10-2.py 
# Pg.8/23
def openBox():
    global count
    print("종이 상자를 엽니다.")
    count -= 1
    if count == 0:
        print("반지를 넣고 반환합니다.")
        return
    openBox()
    print("종이 상자를 닫습니다.")
    
count = 10
openBox()

# 4 ~ 7행 중요.

# 8행에서 openBox()가 호출되면, 4~7행이 다시 실행된다. ****