📸 Image Stitching with OpenCV
OpenCV와 Python을 활용하여 여러 장의 이미지를 하나의 파노라마 사진으로 합성하는 프로젝트입니다. ORB(Oriented FAST and Rotated BRIEF) 특징점 검출 알고리즘과 Homography 변환을 사용하여 정교한 이미지 스티칭을 구현했습니다.

🚀 주요 기능
Feature Extraction: ORB 알고리즘을 사용한 빠르고 효율적인 특징점 추출

Feature Matching: BFMatcher와 RANSAC 알고리즘을 이용한 정확한 이미지 매칭 및 이상치(Outlier) 제거

Image Warping: 계산된 Homography 행렬을 바탕으로 이미지를 투영 변환(Perspective Transform)

Panorama Construction: 여러 이미지 간의 좌표 변환을 통한 최종 파노라마 생성

🛠 기술 스택
Language: Python 3.x

Library:

OpenCV: 이미지 처리 및 컴퓨터 비전 알고리즘

NumPy: 행렬 연산 및 수치 계산

Matplotlib: 결과 이미지 시각화

🔍 구현 원리파노라마 스티칭은 다음과 같은 수학적 단계를 거쳐 수행됩니다.

1.특징점 검출: 각 이미지에서 고유한 특징(모서리, 점 등)을 찾습니다.

2.매칭: 두 이미지 사이의 공통된 특징점을 연결합니다.

3.호모그래피(Homography) 추정:두 평면 사이의 변환 관계를 나타내는 $3 \times 3$ 행렬 $H$를 계산합니다.$$p' = Hp$$여기서 $p$는 원본 이미지의 좌표, $p'$는 타겟 평면의 좌표입니다.

4.추정:두 평면 사이의 변환 관계를 나타내는 $3 \times 3$ 행렬 $H$를 계산합니다.

$$p' = Hp$$여기서 $p$는 원본 이미지의 좌표, $p'$는 타겟 평면의 좌표입니다.이미지 왜곡(Warping) 및 병합: $H$ 행렬을 이용해 이미지를 이어 붙입니다.

<img width="1502" height="868" alt="image" src="https://github.com/user-attachments/assets/8bb23342-45f3-45a6-9ebc-e46c2f8901d0" />
