import base64
import io
import sys
import time

from PIL import Image
from ultralytics import YOLO

가중치_파일 = "yolov8n.pt"
기본_신뢰도 = 0.25

한글_이름 = {
    "person": "사람", "bicycle": "자전거", "car": "자동차", "motorcycle": "오토바이",
    "airplane": "비행기", "bus": "버스", "train": "기차", "truck": "트럭", "boat": "보트",
    "traffic light": "신호등", "fire hydrant": "소화전", "stop sign": "정지 표지판",
    "parking meter": "주차 미터기", "bench": "벤치", "bird": "새", "cat": "고양이",
    "dog": "강아지", "horse": "말", "sheep": "양", "cow": "소", "elephant": "코끼리",
    "bear": "곰", "zebra": "얼룩말", "giraffe": "기린", "backpack": "배낭", "umbrella": "우산",
    "handbag": "핸드백", "tie": "넥타이", "suitcase": "여행 가방", "frisbee": "프리스비",
    "skis": "스키", "snowboard": "스노보드", "sports ball": "공", "kite": "연",
    "baseball bat": "야구 방망이", "baseball glove": "야구 글러브", "skateboard": "스케이트보드",
    "surfboard": "서프보드", "tennis racket": "테니스 라켓", "bottle": "병", "wine glass": "와인잔",
    "cup": "컵", "fork": "포크", "knife": "칼", "spoon": "숟가락", "bowl": "그릇",
    "banana": "바나나", "apple": "사과", "sandwich": "샌드위치", "orange": "오렌지",
    "broccoli": "브로콜리", "carrot": "당근", "hot dog": "핫도그", "pizza": "피자",
    "donut": "도넛", "cake": "케이크", "chair": "의자", "couch": "소파", "potted plant": "화분",
    "bed": "침대", "dining table": "식탁", "toilet": "변기", "tv": "TV", "laptop": "노트북",
    "mouse": "마우스", "remote": "리모컨", "keyboard": "키보드", "cell phone": "휴대전화",
    "microwave": "전자레인지", "oven": "오븐", "toaster": "토스터", "sink": "싱크대",
    "refrigerator": "냉장고", "book": "책", "clock": "시계", "vase": "꽃병",
    "scissors": "가위", "teddy bear": "곰 인형", "hair drier": "헤어드라이어", "toothbrush": "칫솔",
}

_상태 = {}


def 모델_불러오기():
    if _상태:
        return
    _상태["모델"] = YOLO(가중치_파일)


def 불러왔는가():
    return bool(_상태)


def _이미지를_문자열로(결과) -> str:
    bgr = 결과.plot()
    rgb = bgr[:, :, ::-1].copy()
    그림 = Image.fromarray(rgb)
    버퍼 = io.BytesIO()
    그림.save(버퍼, format="JPEG", quality=90)
    return base64.b64encode(버퍼.getvalue()).decode("ascii")


def 예측(이미지: Image.Image, 신뢰도_기준: float = 기본_신뢰도) -> dict:
    if not _상태:
        raise RuntimeError("모델이 아직 로드되지 않았습니다. 모델_불러오기()를 먼저 호출하세요.")

    이미지 = 이미지.convert("RGB")
    결과 = _상태["모델"].predict(이미지, conf=신뢰도_기준, verbose=False)[0]
    이름들 = 결과.names

    탐지_목록 = []
    개수 = {}
    for 상자 in 결과.boxes:
        영문 = 이름들[int(상자.cls[0])]
        한글 = 한글_이름.get(영문, 영문)
        x1, y1, x2, y2 = [float(값) for 값 in 상자.xyxy[0].tolist()]
        탐지_목록.append({
            "라벨": 한글,
            "영문_라벨": 영문,
            "신뢰도": float(상자.conf[0]),
            "상자": {"x1": x1, "y1": y1, "x2": x2, "y2": y2},
        })
        개수[한글] = 개수.get(한글, 0) + 1

    return {
        "총_개수": len(탐지_목록),
        "개수": 개수,
        "탐지": 탐지_목록,
        "주석_이미지": _이미지를_문자열로(결과),
    }


if __name__ == "__main__":
    시작_시각 = time.time()
    모델_불러오기()
    print(f"모델 로딩 시간: {time.time() - 시작_시각:.2f}초\n")

    for 경로 in sys.argv[1:]:
        사진 = Image.open(경로)
        시작_시각 = time.time()
        결과 = 예측(사진)
        밀리초 = (time.time() - 시작_시각) * 1000
        print(f"{경로}  [{밀리초:.0f}ms]")
        print(f"  총 {결과['총_개수']}개: {결과['개수']}")
        for 항목 in 결과["탐지"]:
            print(f"     {항목['라벨']:<12} {항목['신뢰도']:.2f}")
        print()