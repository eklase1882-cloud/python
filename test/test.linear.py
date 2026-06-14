import numpy as np
import matplotlib.pyplot as plt

def shear_transform(points, shear_x=0, shear_y=0):
    """
    층 밀림 변환을 수행하는 함수
    points: (2, N) 형태의 2차원 좌표 배열
    shear_x: x축 방향 밀림 인자
    shear_y: y축 방향 밀림 인자
    """
    # 층 밀림 변환 행렬 정의
    # [[1, mx], [my, 1]]
    shear_matrix = np.array([[1, shear_x],
                             [shear_y, 1]])
    
    # 행렬 곱을 통해 새로운 좌표 계산
    sheared_points = np.dot(shear_matrix, points)
    return sheared_points

# 1. 기본 도형 데이터 (사각형)
# [[x1, x2, x3, x4], [y1, y2, y3, y4]]
points = np.array([[0, 2, 2, 0, 0],
                   [0, 0, 1, 1, 0]])

# 2. 변환 적용 (x축 방향으로 1.5만큼 밀림)
sheared_points = shear_transform(points, shear_x=1.5, shear_y=0)

# 3. 결과 시각화
plt.figure(figsize=(8, 5))
plt.plot(points[0, :], points[1, :], 'b--', label='Original')
plt.plot(sheared_points[0, :], sheared_points[1, :], 'r', label='Sheared')
plt.grid(True)
plt.legend()
plt.axis('equal')
plt.title('Shear Transformation')
plt.show()
