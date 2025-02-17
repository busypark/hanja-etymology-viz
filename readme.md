# [pivot] tkinter Canvas → matplotlib + PIL 조합으로 전환

| 항목 | 내용 |
|------|------|
| 브랜치 | `exp/tkinter-ui` |
| 날짜 | 2025-02-17 (월) 14:33:21 |
| 타입 | `pivot:` |

## 판단

matplotlib은 이미 zoom·pan 이벤트 구조를 갖추고 있고, `AnnotationBbox + OffsetImage`로 PIL 이미지를 노드로 올릴 수 있음. tkinter는 검색 창 등 보조 팝업 UI로만 사용

---

## 이 시점 전체 파일 목록

- `showInput.py`
