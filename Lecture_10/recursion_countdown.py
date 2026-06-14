def countDown(n):
    if n <= 0:
        print("발사!")
        return
    else:
        print(n)
        countDown(n-1)
        
countDown(10)