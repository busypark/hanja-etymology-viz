# [event] 마우스 휠 줌 + 가운데 버튼 드래그 패닝

| 항목 | 내용 |
|------|------|
| 브랜치 | `main` |
| 날짜 | 2025-02-26 (수) 10:08:33 |
| 타입 | `event:` |

## 신규/수정 파일

- `plt_mouseEvents.py` — 신규 (`on_zoom`, `on_motion`, `on_press`, `on_release`, `on_resize`)
- `visualize.py` — 수정 (`connectEvents` 이벤트 연결 추가)

## 배경

조상 트리가 깊어질수록 전체가 한 화면에 들어오지 않으므로, 시야 이동과 확대/축소 기능이 필요

## 변경 내용

- `scroll_event` → `on_zoom`: `event.step < 0`이면 1.2배 축소, 양수면 1/1.2배 확대
- 마우스 위치(`event.xdata`, `ydata`)를 중심으로 `xlim`·`ylim` 재계산
- `button_press_event(button==2)` → `pan_start` 저장
- `motion_notify_event` → `dx`, `dy` 계산 후 `xlim`·`ylim` shift
- `button_release_event(button==2)` → `pan_start = None`
- `resize_event` → `repositionAllDescriptions`, `repositionChildren` 호출

## 결과

휠로 마우스 위치 기준 확대/축소, 가운데 버튼 드래그로 시야 이동이 동작함

## 판단

줌·패닝 시 설명 텍스트 위치가 캔버스와 어긋나는 문제 발견 → `repositionAllDescriptions` 필요성 확인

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
