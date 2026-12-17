import json, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out={}
for c in ["US","IN"]:
    d=json.load(open(f"{ROOT}/knowledge/products/{c}.json"))
    out[c]={"cur":d["currency"],"items":d["products"]}
cond=json.load(open(f"{ROOT}/knowledge/conditions.json"))["conditions"]
js="const PRODUCTS="+json.dumps(out,ensure_ascii=False)+";const COND="+json.dumps(cond,ensure_ascii=False)+";"
js=js.replace("<","\\u003c")
t=open(f"{ROOT}/app/template.html").read()
open(f"{ROOT}/app/index.html","w").write(t.replace("<script>__PRODUCTS__</script>","<script>"+js+"</script>"))
print("built")
