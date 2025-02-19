# [exp] networkx spring_layout으로 한자 DAG 배치 시도

| 항목 | 내용 |
|------|------|
| 브랜치 | `exp/nx-spring-layout` |
| 날짜 | 2025-02-19 (수) 16:08:55 |
| 타입 | `exp:` |

> main의 `init` 커밋(14:07) 이후 레이아웃 방법을 탐색하기 위해 분기

## 신규/수정 파일

- `visualize.py` — 신규 (spring_layout 실험 버전)

## 가설

networkx 내장 `spring_layout`(Fruchterman-Reingold)으로 한자 DAG를 배치하면 별도 의존성 없이 그래프를 렌더링할 수 있다

## 설정

- `nx.spring_layout(G, seed=42)` 적용
- 한자 수 ~10~20개 규모의 DAG에 적용

## 결과

- 물리 기반 배치이므로 조상·자손 관계가 상하로 명확하게 분리되지 않음
- 동일 깊이의 노드가 수평으로 정렬되지 않아 계층 구조 파악이 어려움
- 엣지 교차도 많음

## 판단

한자 자원 트리는 명확한 방향성(자식 → 부모)을 가지므로 계층 레이아웃이 필수. graphviz `dot` 알고리즘으로 전환 → `pivot`

---

## 이 시점 전체 파일 목록

- `transformOldToNew.py`
- `table_info (old db).txt`
- `table_description (old db).txt`
- `constants.py`
- `file_management.py`
- `hanja(utf-8).csv`
- `visualize.py`
