# 오늘의 핫딜

X·스레드·인스타 프로필 링크용 한 페이지 사이트 (GitHub Pages).

- `deals.json` 딜 목록. 페이지가 이 파일을 읽어 날짜별로 보여줌 (오늘 딜이 위, 지난 딜은 흐리게).
- 딜 추가: `python3 tools/add_deal.py --title "상품명" --price 12630 --url <파트너스 링크> --note "평소 14,800원대" --desc "한 줄 설명"` 후 커밋·푸시.
- 품절·종료 표시: `python3 tools/end_deal.py "상품명 일부"` (되돌리기 `--undo`). 회색 처리 + 링크 막힘.
- 상단 쿠팡 파트너스 대가성 문구는 지우지 말 것.
