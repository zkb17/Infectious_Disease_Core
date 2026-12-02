from pathlib import Path
import json,re
root=Path(__file__).resolve().parent
p=root/'index.html'
text=p.read_text(encoding='utf-8')
data=json.loads((root/'data.json').read_text(encoding='utf-8'))
encoded=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
text,n=re.subn(r'(<script id="dataset" type="application/json">).*?(</script>)',lambda m:m[1]+encoded+m[2],text,count=1,flags=re.S)
assert n==1
p.write_text(text,encoding='utf-8')
