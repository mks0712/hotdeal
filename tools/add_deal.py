"""deals.json에 딜 추가. 사용:
python3 tools/add_deal.py --title "상품명" --price 12630 --url https://link.coupang.com/a/xxx \
  [--note "평소 14,800원대"] [--desc "한 줄 설명"] [--badge 역대가] [--store 쿠팡] [--date 2026-12-18]
같은 url이 이미 있으면 덮어씀. 60일 지난 딜은 자동 삭제. 커밋·푸시는 따로."""
import argparse, json, os, re
from datetime import datetime, timedelta, timezone
KST = timezone(timedelta(hours=9))
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'deals.json')
a = argparse.ArgumentParser()
for k in ('title', 'url'): a.add_argument('--' + k, required=True)
a.add_argument('--price', type=int, required=True)
for k in ('note', 'desc', 'badge', 'date'): a.add_argument('--' + k, default='')
a.add_argument('--store', default='쿠팡')
o = a.parse_args()
now = datetime.now(KST)
date = o.date or now.strftime('%Y-%m-%d')
data = json.load(open(P, encoding='utf-8'))
slug = re.sub(r'[^0-9a-zA-Z가-힣]+', '-', o.title).strip('-')[:30]
deal = {'id': f'{date}-{slug}', 'date': date, 'store': o.store, 'badge': o.badge, 'title': o.title,
        'price': o.price, 'note': o.note, 'desc': o.desc, 'url': o.url}
cut = (now - timedelta(days=60)).strftime('%Y-%m-%d')
data['deals'] = [deal] + [d for d in data['deals'] if d['url'] != o.url and d['date'] >= cut]
data['updated'] = now.isoformat(timespec='seconds')
json.dump(data, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
open(P, 'a').write('\n')
print('added', deal['id'], '| total', len(data['deals']))
