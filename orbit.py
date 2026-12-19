"""Offline, source-linked observations. No external APIs or accounts."""
import csv
import datetime as dt
import json
import sys
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def load(name):
    return json.loads((ROOT/'facts'/name).read_text('utf-8'))

def comparisons():
    facts = load('issuer.json')
    rows = []
    for prior, now in zip(facts, facts[1:]):
        def index(label):
            return int(label[2:6])*4 + int(label[-1])
        if index(now['period'])-index(prior['period']) != 1 or prior['date'] >= now['date']:
            raise ValueError('Missing or out-of-order quarter')
        g, a, w = prior['next_usdm'], now['revenue_usdm'], prior['tolerance_pct']
        if min(g,a,w)<=0 or w>=100:
            raise ValueError('Invalid USD millions or range')
        lo, hi = g*(100-w)/100, g*(100+w)/100
        rows.append(dict(period=now['period'],date=now['date'],guide_date=prior['date'],
            actual=a,mid=g,low=lo,high=hi,gap=a-g,
            gap_pct=round(100*(a/g-1),4),unit='USD millions',
            band='above' if a>hi else 'below' if a<lo else 'within',
            basis='original management guidance',consensus=None,
            prior_source=prior['release'],source=now['release'],
            preliminary='https://nvidianews.nvidia.com/news/nvidia-announces-preliminary-financial-resultsfor-second-quarter-fiscal-2023' if now['date']=='2022-08-24' else None))
    return rows

def supplier(code, as_of):
    """Conservative as-of rule. Same-day Chinese filings are withheld."""
    dt.date.fromisoformat(as_of)
    co = load('cn.json').get(code)
    if co is None:
        raise ValueError('Choose one of 002837, 002028, 002922 or 600089')
    report = load('reports.json')[code]
    result = dict(code=code,name=co['name'],title=co['title'],as_of=as_of,
                  nvidia_order='unverified',business=None,results=None)
    if report['date'] < as_of:
        result['business']=dict(**report,page=co['business_page'],scope=co['scope'])
    if co['date'] < as_of:
        result['results']=dict(period='Jan-Sep 2026, consolidated, YoY %',
          **{key:co[key] for key in ('revenue_yoy','parent_profit_yoy','ocf_yoy','date','source','page')})
    return result

def brief(period, code):
    row=next((x for x in comparisons() if x['period']==period),None)
    if row is None:
        raise ValueError('Unknown fiscal quarter')
    return dict(issuer=row,company=supplier(code,row['date']),
        limitations=['No analyst consensus data','No NVIDIA order verified',
        'China disclosures predate the US release and cannot establish a later effect.'])

def render():
    demo=ROOT/'demo'
    demo.mkdir(exist_ok=True)
    rows=comparisons()
    data=dict(rows=rows,companies=[supplier(c,rows[-1]['date']) for c in load('cn.json')])
    template=(ROOT/'app.html').read_text('utf8')
    for lang in ('zh','en'):
        page=template.replace('__LANG__',lang).replace('/*DATA*/',json.dumps(data,ensure_ascii=False).replace('<','\\u003c'))
        (demo/f'orbit-alpha-{lang}.html').write_text(page,'utf8')
    with (demo/'guidance.csv').open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

if __name__=='__main__':
    if '--build' in sys.argv:
        render()
    else:
        print(json.dumps(brief(*sys.argv[1:3]) if len(sys.argv)==3 else comparisons(),indent=2,ensure_ascii=False))

