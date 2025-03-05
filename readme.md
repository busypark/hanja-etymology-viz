# [data] process_svg.py — SVG 다운로드·PNG 변환·이진화 파이프라인

| 항목 | 내용 |
|------|------|
| 브랜치 | `main` |
| 날짜 | 2025-03-05 (수) 14:11:53 |
| 타입 | `data:` |

## 신규/수정 파일

- `process_svg.py` — 신규

## 배경

`charImages`에 들어갈 갑골문·금문·소전 이미지를 외부에서 SVG로 수집해야 함. 수작업으로 변환하기 번거로우므로 자동화 스크립트 작성

## 변경 내용

- `get_svg_filename`: `Content-Disposition` 헤더 우선, 없으면 URL 경로에서 파일명 추출
- `download_svg`: `requests`로 SVG 다운로드
- `svg_to_png`: `pyvips` thumbnail로 지정 px 변환 (VIPS 바이너리 경로를 `os.environ['path']`에 주입)
- `binarize_resize_png`: 픽셀별 `r+g+b < 382 and alpha > 128` 조건으로 글자 픽셀은 검정(0,0,0,255), 나머지는 흰색(255,255,255,255)으로 이진화하여 워터마크 제거

## 결과

SVG 링크 하나로 PNG 변환·이진화까지 일괄 처리 가능한 파이프라인 완성

## 판단

`main.py` 실행 흐름과는 독립적인 1회성 도구. 이미지 데이터 추가가 필요할 때 단독 실행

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
- `process_svg.py`
