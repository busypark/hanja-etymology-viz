# [feat] childnode 클릭 → 루트 전환 + prev_children 이력 큐

| 항목 | 내용 |
|------|------|
| 브랜치 | `main` |
| 날짜 | 2025-03-03 (월) 14:33:09 |
| 타입 | `feat:` |

## 신규/수정 파일

- `plt_mouseEvents.py` — 수정 (`on_press` childnode 분기 추가)
- `status.py` — 수정 (`prev_children` deque 추가)

## 배경

children 패널의 한자를 클릭하면 그 한자를 새 루트로 삼아 조상 트리를 재구성할 수 있어야 탐색이 자연스러움. 이전 경로도 기억해야 함

## 변경 내용

- `on_press`에서 `a.type == "childnode"`이면: `status.prev_children.append(uC2C(status.childest))`로 이전 루트 저장
- `status.childest = a.unicodeChar`, `status.selected = status.childest`
- `gcaClear()` → `visualize()` → `repositionAllDescriptions()` → `plt.draw()` 순으로 전체 재렌더링
- `prev_children`은 `collections.deque(maxlen=num_prev_children)`으로 최대 10개 유지

## 결과

children 패널 카드를 클릭하면 해당 한자 중심의 트리로 전환되고, 이전 탐색 경로가 큐에 누적됨

## 판단

`gcaClear()` 후 `status.descriptionObjs`도 함께 초기화하여 설명 텍스트 잔류 문제 방지. `plt.draw()` 타이밍이 중요해 `gcfUpdate()` 단독 호출로는 부족하고 `plt.draw()` 명시 필요함을 확인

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
