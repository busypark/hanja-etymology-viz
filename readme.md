# [pivot] spring_layout → graphviz dot 레이아웃으로 전환

| 항목 | 내용 |
|------|------|
| 브랜치 | `exp/nx-spring-layout` |
| 날짜 | 2025-02-20 (목) 09:02:11 |
| 타입 | `pivot:` |

## 판단

`nx.drawing.nx_agraph.graphviz_layout(G, prog="dot")`은 방향 그래프의 계층 구조를 자동으로 상하 배치해줌. 시스템에 graphviz 설치 필요하지만 레이아웃 품질이 압도적으로 나음

---

## 이 시점 전체 파일 목록

- `transformOldToNew.py`
- `table_info (old db).txt`
- `table_description (old db).txt`
- `constants.py`
- `file_management.py`
- `hanja(utf-8).csv`
- `visualize.py`
