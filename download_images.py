"""
이 스크립트는 인터넷에서 공개 도메인 중세 기사 이미지를 다운로드하여
이미지/ 폴더에 저장합니다. 처음 한 번만 실행하면 됩니다.
"""
import urllib.request
import os

# images 폴더가 없으면 생성
os.makedirs("images", exist_ok=True)

# 공개 도메인 중세 기사 관련 이미지 주소 목록 (Wikimedia Commons)
KNIGHT_IMAGES = [
    ("knight_1.jpg", "https://upload.wikimedia.org/wikipedia/commons/thumb/0/07/Rycerz.jpg/640px-Rycerz.jpg"),
    ("knight_2.jpg", "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8e/Knight_of_the_Holy_Spirit.jpg/640px-Knight_of_the_Holy_Spirit.jpg"),
    ("knight_3.jpg", "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6d/Miniatura_medieval_knight.jpg/640px-Miniatura_medieval_knight.jpg"),
    ("knight_4.jpg", "https://upload.wikimedia.org/wikipedia/commons/thumb/9/90/Knight_in_tournament.jpg/640px-Knight_in_tournament.jpg"),
    ("knight_5.jpg", "https://upload.wikimedia.org/wikipedia/commons/thumb/e/e2/A_knight_in_armour.jpg/640px-A_knight_in_armour.jpg"),
    ("knight_6.jpg", "https://upload.wikimedia.org/wikipedia/commons/thumb/3/3c/Medieval_knight_on_horseback.jpg/640px-Medieval_knight_on_horseback.jpg"),
    ("knight_7.jpg", "https://upload.wikimedia.org/wikipedia/commons/thumb/2/24/Knight_heraldry.jpg/640px-Knight_heraldry.jpg"),
    ("knight_8.jpg", "https://upload.wikimedia.org/wikipedia/commons/thumb/8/8c/Medieval_armored_knight.jpg/640px-Medieval_armored_knight.jpg"),
]

print("중세 기사 이미지 다운로드 중...")
for filename, url in KNIGHT_IMAGES:
    path = os.path.join("images", filename)
    try:
        urllib.request.urlretrieve(url, path)
        print(f"  ✅ {filename} 완료")
    except Exception as e:
        print(f"  ❌ {filename} 실패: {e}")

print("\n다운로드 완료! 이제 앱을 실행하세요: streamlit run app.py")
