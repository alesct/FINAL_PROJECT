import sys
import time

import torch
from PIL import Image
from torchvision.models import ResNet18_Weights, resnet18

강아지_범위 = (151, 268)
고양이_범위 = (281, 285)
불확실_기준 = 0.50
상위_개수 = 5

라벨_강아지 = "강아지"
라벨_고양이 = "고양이"
라벨_불확실 = "불확실"

_상태 = {}


def 모델_불러오기():
    if _상태:
        return
    가중치 = ResNet18_Weights.IMAGENET1K_V1
    모델 = resnet18(weights=가중치)
    모델.eval()
    _상태["모델"] = 모델
    _상태["전처리"] = 가중치.transforms()
    _상태["클래스_이름"] = 가중치.meta["categories"]


def 불러왔는가():
    return bool(_상태)


def _그룹_합계(확률, 범위):
    시작, 끝 = 범위
    return float(확률[시작:끝 + 1].sum())


def 그룹_확인():
    모델_불러오기()
    이름들 = _상태["클래스_이름"]
    for 그룹, (시작, 끝) in (("강아지", 강아지_범위), ("고양이", 고양이_범위)):
        print(f"[{그룹}] {시작}번={이름들[시작]!r} ... {끝}번={이름들[끝]!r}")
        print(f"   바로 앞: {시작 - 1}번={이름들[시작 - 1]!r}, 바로 뒤: {끝 + 1}번={이름들[끝 + 1]!r}")
    print("고양이 클래스:", [이름들[i] for i in range(고양이_범위[0], 고양이_범위[1] + 1)])


def 예측(이미지: Image.Image) -> dict:
    if not _상태:
        raise RuntimeError("모델이 아직 로드되지 않았습니다. 모델_불러오기()를 먼저 호출하세요.")

    이미지 = 이미지.convert("RGB")
    입력 = _상태["전처리"](이미지).unsqueeze(0)

    with torch.inference_mode():
        출력 = _상태["모델"](입력)
        확률 = torch.softmax(출력[0], dim=0)

    강아지_점수 = _그룹_합계(확률, 강아지_범위)
    고양이_점수 = _그룹_합계(확률, 고양이_범위)

    if 강아지_점수 >= 고양이_점수:
        최고_라벨, 최고_점수 = 라벨_강아지, 강아지_점수
    else:
        최고_라벨, 최고_점수 = 라벨_고양이, 고양이_점수

    라벨 = 라벨_불확실 if 최고_점수 < 불확실_기준 else 최고_라벨

    상위_확률, 상위_번호 = torch.topk(확률, 상위_개수)
    상위5 = [
        {"라벨": _상태["클래스_이름"][int(번호)], "확률": float(값)}
        for 값, 번호 in zip(상위_확률, 상위_번호)
    ]

    return {
        "라벨": 라벨,
        "신뢰도": 최고_점수,
        "그룹_점수": {라벨_강아지: 강아지_점수, 라벨_고양이: 고양이_점수},
        "상위5": 상위5,
    }


if __name__ == "__main__":
    시작_시각 = time.time()
    모델_불러오기()
    print(f"모델 로딩 시간: {time.time() - 시작_시각:.2f}초\n")

    그룹_확인()
    print()

    for 경로 in sys.argv[1:]:
        사진 = Image.open(경로)
        시작_시각 = time.time()
        결과 = 예측(사진)
        밀리초 = (time.time() - 시작_시각) * 1000
        점수 = 결과["그룹_점수"]
        print(경로)
        print(f"  -> {결과['라벨']} ({결과['신뢰도']:.1%})  "
              f"강아지={점수[라벨_강아지]:.3f} 고양이={점수[라벨_고양이]:.3f}  [{밀리초:.0f}ms]")
        for 항목 in 결과["상위5"]:
            print(f"     {항목['라벨']:<28} {항목['확률']:.3f}")
        print()