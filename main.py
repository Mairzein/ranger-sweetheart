import json,os,re
W=re.compile(r"[^\W_]+")
M={"happy":"yay","sad":"hug","tired":"nap","anxious":"calm","angry":"vent","excited":"hype","lonely":"alone","bored":"game"}
def N(t):
 r=[]
 for w in W.findall(t):
  if w[0].isupper() and w!="I" and w not in r:r.append(w)
 return r
os.makedirs("/output",exist_ok=True)
for f in os.listdir("/input"):
 if f.endswith(".in"):
  c=json.load(open("/input/"+f,encoding="utf-8"))
  m={w.lower() for w in W.findall(c["message"]) if len(w)>=3}
  R=[]
  for l in c["history"]:
   if l.startswith("user: ") and m&{w.lower() for w in W.findall(l[6:]) if len(w)>=3}:
    for n in N(l[6:]):
     if n not in R:R.append(n)
  p=c["name"]+", "+M[c["mood"]]+" - I am here."
  if R:p+=" I remember "+" and ".join(R)+"."
  q=[l[11:] for l in c["history"] if l.startswith("companion: ")]
  if q and [w.lower() for w in W.findall(p)]==[w.lower() for w in W.findall(q[-1])]:p+=" today."
  open("/output/"+f[:-3]+".out","w",encoding="utf-8").write(json.dumps({"reply":p,"remember":["met "+n for n in N(c["message"])]},ensure_ascii=False)+"\n")
