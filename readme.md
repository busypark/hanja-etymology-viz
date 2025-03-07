# [fix] 창 리사이즈·줌 후 설명 텍스트·children 위치 어긋남 수정

| 항목 | 내용 |
|------|------|
| 브랜치 | `main` |
| 날짜 | 2025-03-07 (금) 11:05:42 |
| 타입 | `fix:` |

## 신규/수정 파일

- `draw_entity.py` — 수정 (`repositionDescription`, `repositionAllDescriptions`, `repositionChildren` 추가)
- `plt_mouseEvents.py` — 수정 (`on_zoom`, `on_resize`에 리포지셔닝 호출 추가)

## 배경

창 크기를 조절하거나 줌을 사용하면 설명 텍스트가 해당 노드에서 벗어나고, children 카드 위치도 틀어지는 문제가 있었음

## 변경 내용

- `repositionDescription(nodeBox)`: `gca.transData.transform`으로 현재 뷰 기준 픽셀 좌표 재계산 후 동일 오프셋 적용하여 `textObj.set_position` 갱신
- `repositionAllDescriptions`: `gca.artists`에서 `type == "node"`인 것 전부 순회
- `repositionChildren`: `gca.artists`에서 `type == "childnode"`인 것 순회하여 `a.xybox = childrenPosition[i]` 재할당
- `on_zoom`에 `repositionAllDescriptions` 추가
- `on_resize`에 `repositionAllDescriptions` + `repositionChildren` 추가

## 결과

줌·리사이즈 후에도 설명 텍스트와 children 카드 위치가 정확히 유지됨

## 판단

데이터 좌표(transData)와 figure fraction 좌표(`xycoords='figure fraction'`)가 혼용되는 구조이므로, 각 이벤트에서 두 좌표계를 각각 처리해야 함을 정리

---

## 실행 화면

### 1. 초기 실행 — 愛(사랑 애) 조상 트리

![초기 실행 화면](./images/1.png)

`main.py` 실행 직후 기본 상태. 愛를 루트로 조상 한자들이 graphviz dot 레이아웃으로 배치됨. 각 노드 카드에는 한자 대형 글자, 훈음, 갑골문·금문·소전 이미지가 표시되고, 노드 좌상단에 자원 설명 텍스트가 오버레이됨

### 2. 노드 선택 — 人(사람 인) 클릭

![노드 선택 화면](./images/2.png)

愛의 구성요소 중 人(사람 인)을 클릭한 상태. 선택된 노드(人)에 주황색 테두리가 표시되고, 화면 좌우 가장자리에 人을 rootGroup에 포함하는 파생 한자들(children)이 연두색 테두리 카드로 나열됨

### 3. 루트 전환 — 大(클 대)로 이동

![루트 전환 화면](./images/3.png)

children 패널에서 大(클 대)를 클릭한 상태. 大를 새 루트로 삼아 조상 트리가 재구성되고, 이전 탐색 경로(愛)는 `prev_children` 큐에 저장됨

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
- `searchWindow.py`
- `process_svg.py`
- `images/1.png` — 초기 실행 화면
- `images/2.png` — 人 노드 선택 화면
- `images/3.png` — 大로 루트 전환 화면
