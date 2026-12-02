import json,re,hashlib,time,unicodedata
from pathlib import Path
from datetime import datetime,timezone,date
from urllib.parse import urljoin,urlsplit
from urllib.robotparser import RobotFileParser
import requests
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1]; DATA=ROOT/'data'
UA='NexoraRadar/3.0 (public procurement discovery)'
TECH=re.compile(r'\b(informatic\w*|tecnolog\w*|comput\w*|switch\w*|router\w*|firewall\w*|servidor\w*|software|hardware|cisco|fortinet|cctv|fibra optica|cableado|ciberseguridad|telecomunic\w*|impresor\w*|licencia\w*|redes|ups|laptop\w*|it equipment|computer\w*|network\w*)\b')
BUY=re.compile(r'\b(adquisici\w*|compra\w*|contrataci\w*|licitaci\w*|cotizaci\w*|invitaci\w*|servicio\w*|suministro\w*|mantenimiento|procurement|tender|rfq|rfp|purchase|supply)\b')
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
def load(p,default): return json.loads(p.read_text(encoding='utf-8')) if p.exists() else default
def save(p,o): p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def extract(html,base):
 soup=BeautifulSoup(html,'html.parser'); found=[]
 for a in soup.select('a[href]'):
  title=' '.join(a.stripped_strings); href=urljoin(base,a['href']); p=urlsplit(href)
  if p.scheme not in ('https','http') or not p.netloc or href.split('#')[0]==base.split('#')[0]: continue
  if len(title)<12 or len(title)>500: continue
  n=norm(title)
  if not TECH.search(n) or not BUY.search(n): continue
  found.append((title,href.split('#')[0]))
 return found

def allowed(url,session):
 p=urlsplit(url); r=session.get(f'{p.scheme}://{p.netloc}/robots.txt',timeout=15,allow_redirects=False)
 if r.status_code==404: return True
 if r.status_code!=200: return False
 rp=RobotFileParser(); rp.parse(r.text.splitlines()); return rp.can_fetch(UA,url)
def fetch(url,session):
 for _ in range(5):
  if not allowed(url,session): raise ValueError('robots.txt no autoriza o no se pudo consultar')
  with session.get(url,timeout=25,allow_redirects=False,stream=True) as r:
   if r.is_redirect:
    url=urljoin(url,r.headers['Location']); continue
   r.raise_for_status()
   if 'html' not in r.headers.get('Content-Type','').lower(): raise ValueError('No es HTML; revisión manual')
   chunks=[]; total=0
   for chunk in r.iter_content(65536):
    total+=len(chunk)
    if total>5_000_000: raise ValueError('Página demasiado grande')
    chunks.append(chunk)
   return b''.join(chunks),url
 raise ValueError('Demasiadas redirecciones')
def details(url,session):
 from intelligence import analyze
 # Only public HTML, using existing robots and size checks. PDF links remain manual.
 html,base=fetch(url,session)
 soup=BeautifulSoup(html,'html.parser')
 for tag in soup.select('script,style,nav,footer,header'): tag.decompose()
 return soup.get_text(' ',strip=True)[:120000]
def main():
 from intelligence import analyze
 directory=load(DATA/'directorio.json',[]); state=load(DATA/'convocatorias.json',{'items':[]}); items={i['id']:i for i in state['items']}; now=datetime.now(timezone.utc).isoformat(); results=[]; seen=set(); budget=30; session=requests.Session(); session.headers['User-Agent']=UA
 for d in directory:
  if not d['auto'] or d['u'] in seen: continue
  seen.add(d['u']); result={'name':d['n'],'url':d['u'],'count':0,'status':'error','detail':''}
  try:
   html,base=fetch(d['u'],session); matches=extract(html,base)
   for title,url in matches:
    key=hashlib.sha256((url+'|'+norm(title)).encode()).hexdigest()[:24]
    if key not in items: items[key]={'id':key,'title':title,'url':url,'source':d['n'],'sector':d['c'],'first_seen':now,'deadline':None,'amount':None,'experience':'Pendiente de verificar','status':'Vigencia no verificada'}
    items[key]['last_seen']=now
    item=items[key]
    if not item.get('priority'): item.update(analyze(title,title))
    if budget>0 and (not item.get('detail_checked') or item.get('detail_error')):
     budget-=1
     try:
      if urlsplit(url).netloc != urlsplit(base).netloc: raise ValueError('Dominio externo: revisar manualmente')
      text=details(url,session); item.update(analyze(text,title)); item['detail_checked']=now; item.pop('detail_error',None)
     except Exception as e: item['detail_error']=str(e)[:250]; item['detail_checked']=now
     time.sleep(1)
   result.update(status='consultado',count=len(matches),detail='Coincidencias preliminares; no confirma vigencia ni elegibilidad')
  except Exception as e: result['detail']=str(e)[:300]
  results.append(result); time.sleep(1)
 save(DATA/'convocatorias.json',{'updated':now,'items':sorted(items.values(),key=lambda i:i['first_seen'],reverse=True),'sources':results})
if __name__=='__main__': main()
