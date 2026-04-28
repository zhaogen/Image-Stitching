import cv2
import numpy as np
import matplotlib.pyplot as plt

def get_matches(img1, img2):
    gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

    # 1. 특징점 추출기 개선 (nfeatures를 늘리고 scaleFactor 조절)
    orb = cv2.ORB_create(nfeatures=5000, scaleFactor=1.2, nlevels=8)
    kp1, des1 = orb.detectAndCompute(gray1, None)
    kp2, des2 = orb.detectAndCompute(gray2, None)

    if des1 is None or des2 is None:
        return None, None

    # 2. BFMatcher 설정 (CrossCheck=True로 더 엄격하게 매칭)
    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = bf.match(des1, des2)
    
    # 거리순으로 정렬
    matches = sorted(matches, key=lambda x: x.distance)
    
    # 상위 15% 좋은 매칭점만 사용
    good = matches[:int(len(matches) * 0.15)]

    if len(good) < 10: # 매칭점이 너무 적으면 실패
        return None, None

    pts1 = np.float32([kp1[m.queryIdx].pt for m in good])
    pts2 = np.float32([kp2[m.trainIdx].pt for m in good])

    return pts1, pts2

def stitch_images(img_to_warp, img_base):
    pts1, pts2 = get_matches(img_to_warp, img_base)
    
    if pts1 is None:
        print("매칭점이 부족하여 스테칭을 진행할 수 없습니다.")
        return img_base

    # 3. RANSAC 임계값 조정 (왜곡 방지)
    H, mask = cv2.findHomography(pts1, pts2, cv2.RANSAC, 4.0)

    h1, w1 = img_to_warp.shape[:2]
    h2, w2 = img_base.shape[:2]

    # 좌표 변환을 위한 모서리 계산
    corners_img1 = np.float32([[0,0], [0,h1], [w1,h1], [w1,0]]).reshape(-1,1,2)
    warped_corners = cv2.perspectiveTransform(corners_img1, H)
    corners_img2 = np.float32([[0,0], [0,h2], [w2,h2], [w2,0]]).reshape(-1,1,2)

    all_corners = np.concatenate((warped_corners, corners_img2), axis=0)
    [xmin, ymin] = np.int32(all_corners.min(axis=0).ravel() - 0.5)
    [xmax, ymax] = np.int32(all_corners.max(axis=0).ravel() + 0.5)

    translation = [-xmin, -ymin]
    T = np.array([[1, 0, translation[0]], [0, 1, translation[1]], [0, 0, 1]])

    # 이미지 워핑
    result = cv2.warpPerspective(img_to_warp, T @ H, (xmax - xmin, ymax - ymin))
    
    # 4. 베이스 이미지 배치 (단순 덮어쓰기보다 마스킹 고려 가능하나 여기선 위치 수정)
    # 기존 result 영역에 img_base를 합성
    base_part = result[translation[1]:h2+translation[1], translation[0]:w2+translation[0]]
    
    # 검은색이 아닌 부분만 남기고 img_base로 채우기 (블렌딩 기초)
    mask_base = cv2.cvtColor(img_base, cv2.COLOR_BGR2GRAY) > 0
    result[translation[1]:h2+translation[1], translation[0]:w2+translation[0]][mask_base] = img_base[mask_base]

    return result

# --- 실행 부분 ---
img1 = cv2.imread("img1.jpg") # Left
img2 = cv2.imread("img2.jpg") # Center (기준)
img3 = cv2.imread("img3.jpg") # Right

if img1 is None or img2 is None or img3 is None:
    print("이미지를 불러올 수 없습니다.")
else:
    # 순서 중요: 1을 2에 붙이고, 그 결과에 3을 붙임
    # 또는 1->2 붙인 결과와 3->(1+2)를 붙임
    print("Step 1: 왼쪽 이미지를 중앙에 붙이는 중...")
    step1 = stitch_images(img1, img2)
    
    print("Step 2: 오른쪽 이미지를 결과물에 붙이는 중...")
    final = stitch_images(img3, step1)

    plt.figure(figsize=(15, 8))
    plt.imshow(cv2.cvtColor(final, cv2.COLOR_BGR2RGB))
    plt.axis('off')
    plt.title("Improved Panorama")
    plt.show()