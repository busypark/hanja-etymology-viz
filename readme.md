# [init] constants.py, file_management.py 골격 작성

| 항목 | 내용 |
|------|------|
| 브랜치 | `main` |
| 날짜 | 2025-02-19 (수) 14:07:33 |
| 타입 | `init:` |

## 신규/수정 파일

- `constants.py` — 신규
- `file_management.py` — 신규
- `hanja(utf-8).csv` — 신규 (마이그레이션 결과물)

## 배경

경로, 색상, 유니코드 변환 함수 등이 산재할 경우 유지보수가 어려우므로 공통 모듈로 분리

## 변경 내용

- `constants.py`에 `hanja_path`, `image_path`, `font_path`(HanBatang), 노드 크기·여백·색상(rgb/rgbf/rgbs 3종) 일괄 정의
- `uC2C`, `C2uC`, `uCinRange`, `hexToint`, `rgbTocolor` 유틸 함수 작성
- `file_management.py`에서 CSV를 `unicodeChar` 인덱스로 로드 후 `keyChar` 컬럼 추가 (한중일 통합 한자 영역 `4e00~9fff` 범위 여부로 분기)

## 결과

어디서든 `from file_management import hanja_csv`로 데이터 접근 가능, `from constants import ...`로 경로·색상 일관 사용

## 판단

구조 확정. 이후 모든 모듈이 이 두 파일에 의존

---

## 이 시점 전체 파일 목록

- `transformOldToNew.py`
- `table_info (old db).txt`
- `table_description (old db).txt`
- `constants.py`
- `file_management.py`
- `hanja(utf-8).csv`
