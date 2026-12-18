"""품절·종료된 딜 표시. 사용: python3 tools/end_deal.py "고추장"   (상품명 또는 url 일부)
--undo 로 되돌림. 끝난 딜은 페이지에서 회색 + '품절·종료' 표시, 링크 막힘. 커밋·푸시는 따로."""
import json, os, sys
from datetime import datetime, timedelta, timezone
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'deals.json')
args = [a for a in sys.argv[1:] if a != '--undo']; undo = '--undo' in sys.argv
if not args: sys.exit(__doc__)
data = json.load(open(P, encoding='utf-8'))
hit = [d for d in data['deals'] if args[0] in d['title'] or args[0] in d['url']]
if not hit: sys.exit('찾는 딜 없음: ' + args[0])
for d in hit:
    if undo: d.pop('ended', None)
    else: d['ended'] = True
    print(('되돌림' if undo else '종료 표시'), d['id'])
data['updated'] = datetime.now(timezone(timedelta(hours=9))).isoformat(timespec='seconds')
json.dump(data, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2); open(P, 'a').write('\n')
