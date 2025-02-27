# [event] 노드 좌클릭 선택 + 테두리 색 변경

| 항목 | 내용 |
|------|------|
| 브랜치 | `main` |
| 날짜 | 2025-02-27 (목) 13:55:44 |
| 타입 | `event:` |

## 신규/수정 파일

- `draw_entity.py` — 수정 (`changeNodeSelection` 추가)
- `plt_mouseEvents.py` — 수정 (`on_press` node 클릭 분기 추가)
- `status.py` — 수정 (`selected` 갱신 로직 연동)

## 배경

여러 노드 중 하나를 선택하여 그 한자에 대한 추가 정보(children 목록 등)를 보여주려면 선택 상태 추적이 필요

## 변경 내용

- `button_press_event(button==1)` → `gca.artists` 순회하여 `a.contains(event)[0]`으로 클릭 대상 판별
- `a.type == "node"`이면 `changeNodeSelection(a)` 호출
- `changeNodeSelection`: 기존 선택 노드를 `rgb_node_edge`(회색)로, 새 선택 노드를 `rgb_node_edge_selected`(주황)으로 PIL 이미지 재생성 후 `offsetbox.set_data`로 교체
- `status.selected` 갱신, `status.updateChildren`, `status.setWindowName` 호출 후 `canvas.draw_idle()`

## 결과

클릭한 노드가 주황색 테두리로 하이라이트되고, 창 제목이 현재 `childest`·`selected` 정보로 갱신됨

## 판단

PIL 이미지 재생성 방식이 깔끔하게 동작함. 전체 재렌더링 없이 해당 노드 이미지만 교체하여 성능 문제 없음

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
