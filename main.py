import json,os,re
W=re.compile(r"[^\W_]+")
def N(t):
 r=[]
 for w in W.findall(t):
  if w[0].isupper() and w!="I" and w not in r:r.append(w)
 return r
os.makedirs("/output",exist_ok=True)
for f in os.listdir("/input"):
 if f.endswith(".in"):
  c=json.load(open("/input/"+f,encoding="utf-8"))
  g=c["message"]
  m={w.lower() for w in W.findall(g) if len(w)>=3}
  R=[];q=""
  for l in c["history"]:
   if l[0]=="u":
    if m&{w.lower() for w in W.findall(l[6:]) if len(w)>=3}:
     for n in N(l[6:]):
      if n not in R:R.append(n)
   else:q=l[11:]
  p=c["name"]+","+"yay hug nap calm vent hype alone game".split()["happy sad tired anxious angry excited lonely bored".split().index(c["mood"])]+"!"
  if R:p+=" "+",".join(R)+"."
  if q and [w.lower() for w in W.findall(p)]==[w.lower() for w in W.findall(q)]:p+=" ok."
  E=[]
  for x in N(g):
   if E and len(E[-1]+x)<99:E[-1]+=", "+x
   else:E.append(x)
  open("/output/"+f[:-3]+".out","w").write(json.dumps({"reply":p,"remember":E}))
