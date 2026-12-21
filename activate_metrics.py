"""Generate exact static-page changes in a staging copy, not a deployment."""
from pathlib import Path
from urllib.parse import urlsplit
import argparse, hashlib
PAGES=("index.html","communities.html","college-guidance.html","graduate-planner.html",
 "career-development.html","innovation-consulting.html","creative-production.html","media-center.html",
 "giving-center.html","institute.html","academies-and-camps.html","xgens.html","schools.html",
 "about.html","playing-field.html","discovery/index.html")
ENDPOINT='https://digivations-aggregate-analytics.onrender.com/v1/event'
def script_tag(endpoint=ENDPOINT):
 p=urlsplit(endpoint)
 if p.scheme!='https' or p.netloc!=p.hostname or not p.hostname or p.query or p.fragment or p.path!='/v1/event' or p.hostname!='digivations-aggregate-analytics.onrender.com':
  raise ValueError("Exact verified owner-operated Render HTTPS endpoint required.")
 script=Path(__file__).with_name('website-metrics.js').read_bytes()
 digest=hashlib.sha256(script).hexdigest()[:16]
 tag=f'<script src="/website-metrics.js?v={digest}" data-endpoint="{endpoint}" defer></script>'
 return tag,script
def transform_page(name,old,tag):
 if name not in PAGES:return old
 if old.count('</body>')!=1:raise ValueError(f'Unexpected baseline: {name}')
 if name=='graduate-planner.html':
  old=old.replace('It uses no account, analytics, tracking, external APIs, admissions data or browser storage.', 'The planner itself uses no account, external APIs, admissions data or browser storage. Optional site-wide aggregate page and link counts never include planner information or form contents.')
 if 'website-metrics.js' in old:
  if old.count(tag)==1 and old.count('website-metrics.js')==1:return old
  raise ValueError(f'Unknown measurement configuration: {name}; inspect before changing.')
 return old.replace('</body>',tag+'\n</body>')
def prepare(root,endpoint):
 tag,script=script_tag(endpoint)
 result={name:transform_page(name,(root/name).read_text(encoding='utf-8'),tag) for name in PAGES}
 return result,script
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('staging',type=Path);parser.add_argument('endpoint');parser.add_argument('--write',action='store_true')
 args=parser.parse_args();result,script=prepare(args.staging,args.endpoint)
 print(f'{len(result)} existing public pages prepared; navigation, registration destinations and assets unchanged; only opt-in script and the planner privacy clarification are added.')
 if args.write:
  (args.staging/'website-metrics.js').write_bytes(script)
  for name,new in result.items():(args.staging/name).write_text(new,encoding='utf-8')
