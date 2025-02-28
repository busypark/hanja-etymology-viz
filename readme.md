# [feat] children 패널 — 선택 노드의 파생 한자 나열

| 항목 | 내용 |
|------|------|
| 브랜치 | `main` |
| 날짜 | 2025-02-28 (금) 11:17:28 |
| 타입 | `feat:` |

## 신규/수정 파일

- `draw_entity.py` — 수정 (`drawChildren`, `removeChildren`, `getChildrenPosition` 추가)
- `constants.py` — 수정 (`getChildren` 함수 추가)
- `status.py` — 수정 (`children` 리스트, `updateChildren` 함수 추가)

## 배경

현재 선택된 한자를 `rootGroup`에 포함하는 한자(파생 한자들)를 한눈에 볼 수 있어야 함. 조상 트리에는 표시되지 않으므로 별도 패널이 필요

## 변경 내용

- `constants.getChildren(uC)`: 전체 CSV를 순회하며 `uC`가 `rootGroup`에 포함된 한자 수집
- `getChildrenPosition(n)`: 픽셀 단위 캔버스 크기를 얻어 좌하단부터 위로 `nodeHeight_px` 간격으로 나열, 열이 꽉 차면 우하단부터 2열로
- `xycoords='figure fraction'`으로 절대 위치에 고정
- `AnnotationBbox.type = "childnode"`로 타입 구분
- 노드 선택 변경 시 `removeChildren()` → `drawChildren()` 갱신

## 결과

선택된 한자를 구성요소로 삼는 파생 한자들이 화면 좌우 가장자리에 연두색 테두리 카드로 나열됨

## 판단

`getChildren`이 전체 CSV를 매번 순회하는 구조라 항목 수가 많으면 다소 느릴 수 있으나, 현재 데이터 규모(~514행)에서는 문제없음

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
- `plt_mouseEvents.py`
