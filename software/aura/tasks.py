"""R4 safe digital work tools: explicit, local data only. No shell or flight calls."""
import re,csv,io,statistics

def summarize_text(text, limit=4):
    if not isinstance(text,str) or len(text)>100_000 or not 1<=limit<=10: raise ValueError('Invalid text/limit')
    sentences=[x.strip() for x in re.split(r'(?<=[.!?])\s+|\n+',text) if x.strip()]
    return ' '.join(sentences[:limit]) # extractive preview, not AI reasoning

def table_stats(csv_text,column):
    if not isinstance(csv_text,str) or len(csv_text)>100_000: raise ValueError('Input too large')
    reader=csv.DictReader(io.StringIO(csv_text)); values=[]
    if column not in (reader.fieldnames or []): raise ValueError('Unknown column')
    import math
    for row in reader:
        v=float(row[column]);
        if not math.isfinite(v): raise ValueError('Nonfinite value')
        values.append(v)
    if not values: raise ValueError('No rows')
    return dict(count=len(values),minimum=min(values),maximum=max(values),mean=statistics.mean(values))

def draft_email(subject,points):
    if not isinstance(subject,str) or '\n' in subject or '\r' in subject or len(subject)>200: raise ValueError('Invalid subject')
    if not isinstance(points,list) or len(points)>20 or any(not isinstance(x,str) or len(x)>1000 for x in points): raise ValueError('Invalid points')
    return 'Subject: '+subject+'\n\nHello,\n\n'+'\n'.join(points)+'\n\nRegards,'
