# [node] PIL 기반 노드 카드 렌더링

| 항목 | 내용 |
|------|------|
| 브랜치 | `main` |
| 날짜 | 2025-02-21 (금) 13:44:01 |
| 타입 | `node:` |

## 신규/수정 파일

- `draw_entity.py` — 신규
- `status.py` — 신규

## 배경

matplotlib 기본 텍스트 노드는 정보량이 부족. 한자·훈음을 시각적으로 명확히 표현하는 카드형 노드 이미지가 필요

## 변경 내용

- `PIL.Image.new("RGB", (nodeWidth, nodeHeight))` + `ImageDraw`로 220×100px 캔버스 생성
- 외곽선·세로구분선·가로구분선을 `draw.line`으로 그려 좌(한자)·우상(훈음)·우하(이미지 영역) 3분할
- HanBatang 64pt로 한자 대형 출력
- `dictMP`의 첫 번째 음·훈을 18pt로 우상단에 출력
- 완성된 PIL 이미지를 `OffsetImage + AnnotationBbox`로 matplotlib gca에 업로드
- `status.py`: `childest`, `selected`, `children`, `prev_children`, `descriptionObjs` 전역 상태 정의

## 결과

노드가 카드 형태로 표시되며, 한자와 훈음이 명확히 구분됨

## 판단

시각적 완성도 기준을 충족. 이후 갑금소 이미지 통합으로 진입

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
