# [exp] tkinter Canvas를 메인 그래프 캔버스로 사용 시도

| 항목 | 내용 |
|------|------|
| 브랜치 | `exp/tkinter-ui` |
| 날짜 | 2025-02-17 (월) 10:21:44 |
| 타입 | `exp:` |

## 신규/수정 파일

- `showInput.py` — 신규 (tkinter 다이얼로그 실험 산출물)

## 가설

tkinter Canvas에 직접 선·텍스트·이미지를 그리면 matplotlib 없이 가볍게 그래프를 렌더링할 수 있다

## 설정

`tk.Canvas`에 `canvas.create_line`, `canvas.create_text`, `canvas.create_image`로 networkx 좌표를 직접 매핑 시도

## 결과

- networkx 레이아웃 좌표를 Canvas 픽셀 좌표로 변환하는 스케일링 로직이 번거로움
- 폰트 렌더링(한자 지원)·이미지 합성이 matplotlib + PIL 조합보다 불편함
- 줌·패닝을 직접 구현해야 하는 부담도 큼

## 판단

tkinter Canvas 방식 포기. matplotlib을 캔버스로, PIL을 노드 이미지 생성기로 사용하는 방식으로 전환 → `pivot`

---

## 이 시점 전체 파일 목록

- `showInput.py`
