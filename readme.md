# [viz] 노드별 자원 설명 텍스트 오버레이 추가

| 항목 | 내용 |
|------|------|
| 브랜치 | `main` |
| 날짜 | 2025-02-25 (화) 15:22:08 |
| 타입 | `viz:` |

## 신규/수정 파일

- `draw_entity.py` — 수정 (`drawDescription`, `repositionDescription` 추가)
- `status.py` — 수정 (`descriptionObjs` dict 추가)

## 배경

각 한자의 자원 설명이 CSV에 있으나 노드 카드 안에 넣기엔 텍스트가 너무 길어, 노드 외부 오버레이 방식으로 표시 필요

## 변경 내용

- `gca.transData.transform`으로 노드 데이터 좌표를 픽셀 좌표로 변환 후 오프셋 `-72.715, +44` 적용하여 노드 좌상단에 배치
- `textwrap.fill(width=25)`로 25자 단위 줄바꿈
- `gca.text`에 `bbox={"boxstyle":"square", "ec":(1,1,1), "fc":(0,0,0), "linestyle":"--"}` 지정
- `status.descriptionObjs` dict에 `unicodeChar → textObj` 등록하여 이후 리포지셔닝에 재사용

## 결과

모든 노드 좌상단에 흰 글씨·검은 점선 박스 설명이 표시됨

## 판단

텍스트 위치 기준점이 좌하단임을 확인. 오프셋 값은 경험적으로 조정함

---

## 이 시점 전체 파일 목록

- `transformOldToNew.py`
- `table_info (old db).txt`
- `table_description (old db).txt`
- `constants.py`
- `file_management.py`
- `hanja(utf-8).csv`
- `visualize.py`
- `main.py`
- `draw_entity.py`
- `status.py`
- `charImages/`
