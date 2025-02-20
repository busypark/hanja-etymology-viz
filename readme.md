# [viz] graphviz dot 레이아웃 기반 DAG 시각화 초안

| 항목 | 내용 |
|------|------|
| 브랜치 | `main` |
| 날짜 | 2025-02-20 (목) 10:15:22 |
| 타입 | `viz:` |

## 신규/수정 파일

- `visualize.py` — 신규
- `main.py` — 신규

## 배경

한자의 자원 구조는 명확한 계층 방향성(자식 → 부모)을 가지므로, 상하 계층을 자동으로 배치해주는 레이아웃이 필요. `exp/nx-spring-layout`의 실험 결과 graphviz `dot`으로 방향 확정

## 변경 내용

- `nx.DiGraph`에 `uC`로부터 `rootGroup`을 재귀 탐색하며 노드·엣지 등록 (`enroll_recursively`)
- `nx.drawing.nx_agraph.graphviz_layout(G, prog="dot")`으로 상하 계층 배치
- `nx.draw`로 plt에 invisible하게 등록하여 좌표만 확보
- `plt.xlim`·`plt.ylim`으로 xpad·ytoppad·ybotpad를 반영한 초기 시야 자동 설정
- `main.py`: `visualize()` → `connectEvents()` → `plt.show()` 진입점 작성

## 결과

선택 한자(愛)의 조상 트리가 계층적으로 배치된 DAG가 matplotlib 캔버스에 표시됨

## 판단

레이아웃 방향은 dot이 적합하다고 확정. 이후 노드 이미지 렌더링 단계로 진입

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
