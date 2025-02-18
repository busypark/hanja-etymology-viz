# [data] 구 DB(txt) → CSV 마이그레이션

| 항목 | 내용 |
|------|------|
| 브랜치 | `main` |
| 날짜 | 2025-02-18 (화) 11:23:14 |
| 타입 | `data:` |

## 신규/수정 파일

- `transformOldToNew.py` — 신규
- `table_info (old db).txt` — 신규 (구 DB 원본)
- `table_description (old db).txt` — 신규 (구 DB 원본)

## 배경

기존 데이터는 `인덱스:경로:부수인덱스:훈:음:children인덱스` 형태의 `:` 구분 txt 2개로 관리되고 있었음. 인덱스 기반이라 한자 문자 자체와의 대응이 불명확하고, 부수 관계가 인덱스 번호로만 표현되어 가독성이 낮음

## 변경 내용

- `rcharInfo`, `rcharDescription`을 한 줄씩 파싱
- `cI[1].split("/")[2]`로 한자 문자 추출 후 `format(ord(ch), '04x')`로 유니코드 코드포인트(16진수) 변환
- `cI[3]/cI[4]`에서 훈·음 pairing → `dictMP` dict 구성
- `rootGroup`은 인덱스 → unicodeChar 변환을 2-pass로 처리
- 결과를 `new data (utf-8).csv`로 저장

## 결과

약 514개 한자 항목이 `{unicodeChar, listMP, dictMP, description, rootGroup}` 컬럼의 CSV로 변환 완료

## 판단

이후 모든 데이터 접근은 이 CSV를 기준으로 pandas로 처리. `unicodeChar`를 인덱스로 삼는 구조 확정

---

## 이 시점 전체 파일 목록

- `transformOldToNew.py`
- `table_info (old db).txt`
- `table_description (old db).txt`
