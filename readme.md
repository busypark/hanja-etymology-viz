# [feat] searchWindow 초안 — F3 팝업, 이전 탐색 이력 표시

| 항목 | 내용 |
|------|------|
| 브랜치 | `main` |
| 날짜 | 2025-03-04 (화) 09:52:17 |
| 타입 | `feat:` |

## 신규/수정 파일

- `searchWindow.py` — 신규
- `visualize.py` — 수정 (`connectEvents`에 F3 키 이벤트 연결)

## 배경

특정 한자를 직접 검색해서 이동하는 기능과, 이전 탐색 경로를 GUI로 확인하는 기능이 필요

## 변경 내용

- `visualize.connectEvents`에서 `key_press_event` → `event.key == "f3"`이면 `open_search_window()` 호출
- tkinter `Toplevel` 팝업 구성
- 상단 Entry, 좌측 검색 결과 Listbox, 우측 이전 이력 Listbox 2열 구성
- `grab_set()`으로 포커스 고정 / ESC·X버튼으로 닫기
- `lbPrev`에 `status.prev_children` 역순으로 표시
- 검색 로직은 숫자 입력 시 2·4·8배 표시하는 placeholder로 임시 작성

## 결과

F3 누르면 검색 팝업이 뜨고, 우측에 이전 탐색 이력이 표시됨. 실제 한자 검색 기능은 미구현

## 판단

UI 골격만 완성. 실제 검색(훈·음·한자로 CSV 필터링 후 결과 클릭 시 해당 한자로 이동)은 미완성 상태로 남음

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
