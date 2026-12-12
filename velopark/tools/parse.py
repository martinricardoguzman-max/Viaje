import json,re,sys
def parse(row):
    parts=[p.strip() for p in row.split('|')]
    price=None
    for p in parts:
        m=re.match(r'^\$([\d,]+)$',p)
        if m: price=int(m.group(1).replace(',','')); 
    t=[p for p in parts if re.search(r'\d:\d\d',p)]
    stops=next((p for p in parts if re.match(r'^(Nonstop|\d+ stops?)$',p)),'')
    dur=next((p for p in parts if re.match(r'^\d+ hr( \d+ min)?$|^\d+ min$',p)),'')
    al=parts[3] if len(parts)>3 else ''
    # airline = part after arrival time
    try:
        idx=[k for k,p in enumerate(parts) if re.search(r'\d:\d\d',p)][1]; al=parts[idx+1]
    except Exception: pass
    lay=''
    si=parts.index(stops) if stops in parts else -1
    if si>=0 and si+1<len(parts) and not re.search(r'CO2',parts[si+1]): lay=parts[si+1]
    return dict(price=price,dep=t[0] if t else '',arr=t[1] if len(t)>1 else '',airline=re.sub(r'Operated by.*','',al),stops=stops,dur=dur,lay=lay,raw=row)
if __name__=='__main__':
    d=json.load(open(sys.argv[1]))
    for r in d:
        rows=[parse(x) for x in r.get('rows',[])]
        rows=[x for x in rows if x['price']]
        rows.sort(key=lambda x:x['price'])
        print(r['id'], 'ERR' if 'err' in r else '', [(x['price'],x['airline'][:25],x['stops'],x['dur'],x['lay']) for x in rows[:3]])
