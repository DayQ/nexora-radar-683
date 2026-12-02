import re
from datetime import datetime,date
from zoneinfo import ZoneInfo
from monitor import norm
MONTHS=dict(zip('enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split(),range(1,13)))
def analyze(text, title='', today=None):
    today=today or datetime.now(ZoneInfo('America/La_Paz')).date(); n=norm(text); t=norm(title)
    evidence={}; deadline=None; amount=None; years=None
    for m in re.finditer(r'(?:fecha limite|plazo de presentacion|presentacion de (?:propuestas|ofertas|cotizaciones)|submission deadline|closing date)\s*[:\-–]?\s*(?:hasta\s+el\s+|hasta\s+|el\s+)?(\d{1,2}[/-]\d{1,2}[/-]\d{4}|\d{1,2}\s+de\s+[a-z]+\s+de\s+\d{4})',n):
        try:
            raw=m[1]; parts=raw.split(' de '); d=date(int(parts[2]),MONTHS[parts[1]],int(parts[0])) if len(parts)==3 else datetime.strptime(raw.replace('-','/'),'%d/%m/%Y').date()
            if deadline and deadline!=d.isoformat(): deadline=None; evidence['deadline']='Fechas contradictorias'; break
            deadline=d.isoformat(); evidence['deadline']=text[m.start():m.end()]
        except (ValueError,KeyError): pass
    m=re.search(r'(?:precio referencial|monto referencial|presupuesto referencial)\s*[:\-]?\s*(?:bs\.?|bob)\s*([\d.,]+)',n)
    if m: amount='Bs '+m[1].rstrip('.,'); evidence['amount']=text[m.start():m.end()]
    patterns=[('Exigencia empresarial detectada',r'(?:experiencia (?:general |especifica )?(?:de la empresa|del proponente|empresarial)|empresa debera acreditar)\s*[^.\n]{0,90}'),('Sin exigencia empresarial explícita',r'(?:no se (?:requiere|exige) experiencia empresarial|sin requisito de experiencia empresarial)'),('Experiencia profesional mencionada',r'(?:experiencia (?:del profesional|profesional|del personal)|experiencia del consultor)\s*[^.\n]{0,90}')]
    experience='Pendiente de verificar'; matches=[]
    for label,pat in patterns:
        m=re.search(pat,n)
        if m:
            if label=='Exigencia empresarial detectada' and re.search(r'(?:no se (?:requiere|exige)|sin requisito de)\s*$',n[max(0,m.start()-40):m.start()]): continue
            matches.append((label,m.group()))
    if matches:
        experience=matches[0][0]; evidence['experience']=matches[0][1]
        if len(matches)>1: experience='Requisitos mixtos o ambiguos'; evidence['experience']=' | '.join(x[1] for x in matches)
        m=re.search(r'(\d+)\s+anos',matches[0][1]); years=int(m[1]) if m else None
    m=re.search(r'(?:garantia de (?:seriedad|cumplimiento)|boleta de garantia)[^.\n]{0,80}',n)
    guarantee=m.group() if m else 'No verificada'
    if m: evidence['guarantee']=m.group()
    simple=bool(re.search(r'cotizacion|compra menor|adquisicion menor|rfq|concurso de precios|invitacion directa',t+' '+n[:500]))
    priority='Revisar'; reasons=[]
    if simple: reasons.append('Modalidad potencialmente accesible')
    if experience=='Sin exigencia empresarial explícita': priority='Potencial alta'; reasons.append('Texto indica ausencia de requisito empresarial')
    elif experience=='Exigencia empresarial detectada': priority='Evaluar barrera'; reasons.append('Requisito empresarial detectado')
    elif simple: priority='Potencial alta — sin confirmar'; reasons.append('Experiencia todavía no confirmada')
    if deadline and date.fromisoformat(deadline)<today: priority='Vencida según fecha extraída'
    return dict(deadline=deadline,amount=amount,experience=experience,years=years,guarantee=guarantee,priority=priority,reasons=reasons,evidence=evidence,status=('Fecha extraída vencida' if deadline and date.fromisoformat(deadline)<today else 'Vigencia no confirmada'))
