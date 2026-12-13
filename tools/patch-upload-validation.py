#!/usr/bin/env python3
from pathlib import Path
import sys
p=Path(sys.argv[1] if len(sys.argv)>1 else "index.html")
s=p.read_text(encoding="utf-8")
old="$('upload').addEventListener('change',async ev=>{let f=ev.target.files[0];if(!f)return;try{let wb=XLSX.read(await f.arrayBuffer(),{type:'array',cellDates:true});let parsed=parseSheet(wb);columns=parsed.columns;allRows=parsed.rows;timeCol=findCol(/Access Time/i);cellCol=findCol(/Access Cell/i);typeCol=findCol(/Access Type/i);abCol=findCol(/Abnormal/i);userCol=findCol(/User ID/i);$('search').value='';initFilters();render();$('status').textContent='Loaded '+f.name}catch(e){alert('Could not parse workbook: '+e.message)}});"
new="$('upload').addEventListener('change',async ev=>{const f=ev.target.files?.[0];if(!f)return;try{const wb=XLSX.read(await f.arrayBuffer(),{type:'array',cellDates:true});if(!wb.SheetNames?.length)throw new Error('Workbook tidak memiliki sheet.');const parsed=parseSheet(wb),cols=parsed.columns,rows=parsed.rows;const find=re=>cols.find(c=>re.test(c));const t=find(/Access Time/i),c=find(/Access Cell/i),k=find(/Access Type/i),a=find(/Abnormal/i),u=find(/User ID/i),e=find(/Total Abnormal Events/i);if(!t||!c||!k)throw new Error('Header wajib tidak ditemukan: Access Time, Access Cell, Access Type.');if(!a&&!e)throw new Error('Kolom abnormal tidak ditemukan.');if(!rows.length)throw new Error('Tidak ada baris data.');const valid=rows.some(r=>{const d=new Date(r[t]);return !Number.isNaN(d.getTime())||/\\\\d{4}[-/]\\\\d{1,2}[-/]\\\\d{1,2}/.test(String(r[t]??''));});if(!valid)throw new Error('Access Time tidak valid.');columns=cols;allRows=rows;timeCol=t;cellCol=c;typeCol=k;abCol=a||cols[0];userCol=u||cols[0];$('search').value='';initFilters();render();$('status').textContent='Loaded '+f.name+' · '+rows.length+' records'}catch(e){alert('Upload ditolak: '+e.message+'\\\\nDataset aktif tidak diubah.')}finally{ev.target.value=''}});"
if s.count(old)!=1:
    raise SystemExit(f"ABORT: expected exactly one target handler, found {s.count(old)}. No file changed.")
out=s.replace(old,new,1)
backup=p.with_suffix(p.suffix+".bak")
backup.write_text(s,encoding="utf-8")
p.write_text(out,encoding="utf-8")
print("Patched successfully. Backup:",backup)
