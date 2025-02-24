# [node] 갑골문·금문·소전 이미지 노드 우하단 통합

| 항목 | 내용 |
|------|------|
| 브랜치 | `main` |
| 날짜 | 2025-02-24 (월) 09:31:55 |
| 타입 | `node:` |

## 신규/수정 파일

- `draw_entity.py` — 수정 (이미지 렌더링 로직 추가)
- `charImages/` — 신규 (한자별 갑·금·소전 이미지 폴더)

## 배경

한자의 자원 설명에서 갑골문·금문·소전 이미지를 함께 보여주면 교육적 효과가 높아짐. `selectedImage` 컬럼에 `갑`·`금`·`소` 중 대표 이미지가 지정되어 있음

## 변경 내용

- `isna(selectedImage)` 체크 후 이미지가 있는 경우에만 처리
- `charImages/{keyChar}/{sI}.png` 경로 존재 여부 확인
- `PIL.ImageOps.invert`로 흑백 반전(글자를 밝게, 배경을 어둡게) 후 57×55px로 리사이즈하여 우하단 좌측(102, 42)에 paste
- 이미지 종류(갑·금·소) 텍스트를 36pt로 우하단 우측(172, 42)에 표기

## 결과

이미지 데이터가 있는 한자 노드에는 갑골문·금문·소전 중 하나가 카드 우하단에 표시됨

## 판단

노드 카드 완성. 이후 설명 텍스트 오버레이로 진입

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
- `charImages/` (哥·可·嫁·嘉·加·價 각 소전 이미지 포함)
