import json,urllib.request,urllib.parse,re,html
h={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36","Accept-Language":"zh-CN,zh;q=0.9,en;q=0.8"}
u="https://gateway.36kr.com/api/mis/nav/home/nav/rank/hot"
items=[]; err=""
try:
    req=urllib.request.Request(u,headers=h)
    b=urllib.request.urlopen(req,timeout=60).read()
    try: t=b.decode("utf-8")
    except: t=b.decode("latin-1","ignore")
    try: J=json.loads(t)
    except: J={}
    for a in (J.get('data',{}).get('itemList',[]) if isinstance(J,dict) else []):
      items.append({'id':str(a.get('id') or a.get('itemId')),'title':a.get('title') or a.get('widgetTitle'),'url':'https://36kr.com/p/'+str(a.get('id') or a.get('itemId'))})
except Exception as e:
    err=str(e)[:180]
seen=set(); out=[]
for x in items:
    if not isinstance(x,dict): continue
    k=str(x.get("id") or x.get("title") or "")
    if not k or k in seen: continue
    seen.add(k); out.append(x)
json.dump({"lane":36,"domain":"web_36kr","category":"web","url":u,"count":len(out),"error":err if not out else "","items":out[:6000]},open("BLINDSPOT_SHARD.json","w"),ensure_ascii=False)
