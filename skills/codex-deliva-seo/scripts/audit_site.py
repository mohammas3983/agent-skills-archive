#!/usr/bin/env python3
"""Bounded same-origin public SEO audit. Findings are not indexing or CWV proof."""
import argparse
import collections
import json
import re
import sys
import time
import urllib.error
import urllib.parse as U
import urllib.request as R
import urllib.robotparser
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

CAP = 2 * 1024 * 1024
PRIVATE = re.compile(r'^/(?:api|dashboard|profile|settings|roles|admin|account|private|internal|design-lab|role-reference-temporary)(?:/|$)', re.I)

def origin(url):
    p = U.urlsplit(url)
    if p.scheme not in ('http', 'https') or not p.hostname or p.username or p.password:
        raise ValueError('Only HTTP(S) URLs without credentials are supported')
    return p.scheme.lower(), p.hostname.lower(), p.port or (443 if p.scheme == 'https' else 80)

def normalize(url):
    p = U.urlsplit(url)
    return U.urlunsplit((p.scheme, p.netloc, p.path or '/', p.query, ''))

def permitted(url, base):
    try:
        return origin(url) == origin(base) and not PRIVATE.match(U.unquote(U.urlsplit(url).path))
    except ValueError:
        return False

class NoRedirect(R.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def fetch(url, base, timeout):
    start = time.monotonic()
    result = dict(url=url, status=None, final_url=url, redirects=[], headers={}, body='', bytes=0, error=None)
    opener = R.build_opener(NoRedirect())
    current = normalize(url)
    try:
        for step in range(6):
            if not permitted(current, base):
                raise ValueError('Blocked external, unsupported or private URL')
            try:
                response = opener.open(R.Request(current, headers={'User-Agent':'DELIVA-SEO-Audit/1.0', 'Accept-Encoding':'identity'}), timeout=timeout)
            except urllib.error.HTTPError as error:
                response = error
            with response:
                result.update(status=response.code, final_url=current, headers={k.lower():v for k,v in response.headers.items()})
                if response.code in (301,302,303,307,308):
                    target=normalize(U.urljoin(current,response.headers.get('Location','')))
                    result['redirects'].append(dict(status=response.code,source=current,target=target))
                    if not permitted(target, base):
                        raise ValueError('Blocked external, unsupported or private redirect BEFORE request')
                    if step == 5:
                        raise ValueError('Redirect limit exceeded')
                    current=target
                    continue
                length=response.headers.get('Content-Length')
                if length and length.isdigit() and int(length)>CAP:
                    raise ValueError('Body exceeds 2 MiB cap')
                body=response.read(CAP+1)
                result['bytes']=min(len(body),CAP+1)
                if len(body)>CAP:
                    raise ValueError('Body exceeds 2 MiB cap')
                result['body']=body.decode('utf-8',errors='replace')
                break
    except Exception as error:
        result['error']=str(error)
    result['response_time_ms']=round((time.monotonic()-start)*1000)
    return result

class PageParser(HTMLParser):
    def __init__(self,url):
        super().__init__(convert_charrefs=True)
        self.url=url;self.title='';self.description='';self.canonical=None;self.robots=[];self.h1_count=0
        self.ids=set();self.links=[];self.images_missing_alt=0;self.images_empty_alt=0;self.images_total=0
        self.jsonld=[];self._title=False;self._ld=False;self._buffer=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get('id'):self.ids.add(a['id'])
        if tag=='a' and a.get('name'):self.ids.add(a['name'])
        if tag=='title':self._title=True
        if tag=='h1':self.h1_count+=1
        if tag=='meta':
            name=(a.get('name') or '').lower()
            if name=='description':self.description=a.get('content','')
            if name in ('robots','googlebot'):self.robots.append(a.get('content',''))
        if tag=='link' and 'canonical' in (a.get('rel') or '').lower().split():self.canonical=U.urljoin(self.url,a.get('href',''))
        if tag=='a' and a.get('href'):self.links.append(U.urljoin(self.url,a['href']))
        if tag=='img':
            self.images_total+=1;self.images_missing_alt+=int('alt' not in a);self.images_empty_alt+=int(a.get('alt')=='')
        if tag=='script' and (a.get('type') or '').lower()=='application/ld+json':self._ld=True;self._buffer=[]
    def handle_data(self,data):
        if self._title:self.title+=data
        if self._ld:self._buffer.append(data)
    def handle_endtag(self,tag):
        if tag=='title':self._title=False
        if tag=='script' and self._ld:self.jsonld.append(''.join(self._buffer));self._ld=False

def ld_types(value):
    if isinstance(value,list):return [t for x in value for t in ld_types(x)]
    if not isinstance(value,dict):return []
    t=value.get('@type',[]);types=[t] if isinstance(t,str) else t if isinstance(t,list) else []
    return types+ld_types(value.get('@graph',[]))

def parse_page(result):
    p=PageParser(result['final_url']);p.feed(result['body'])
    valid=True;types=[]
    for raw in p.jsonld:
        try:types+=ld_types(json.loads(raw))
        except (ValueError,TypeError):valid=False
    return dict(title=p.title.strip(),description=p.description,canonical=p.canonical,robots_meta=p.robots,
        is_noindex='noindex' in ','.join(p.robots+[result['headers'].get('x-robots-tag','')]).lower(),
        h1_count=p.h1_count,images_total=p.images_total,images_missing_alt=p.images_missing_alt,images_empty_alt=p.images_empty_alt,
        ids=sorted(p.ids),internal_links=p.links,json_ld_valid=valid if p.jsonld else None,json_ld_types=types)

def parse_sitemap(body):
    if '<!DOCTYPE' in body.upper() or '<!ENTITY' in body.upper():raise ValueError('DTD/entity not supported')
    root=ET.fromstring(body)
    if root.tag!='{http://www.sitemaps.org/schemas/sitemap/0.9}urlset':raise ValueError('Expected sitemap urlset namespace; sitemap indexes require separate review')
    return [e.text.strip() for e in root.findall('{*}url/{*}loc') if e.text]

def audit(base,max_pages,timeout,paths):
    base=normalize(base);origin(base)
    result=dict(base_url=base,method='Bounded raw HTTP; timings/bytes are samples, not rendered DOM or CWV',pages={},summary={})
    robot=fetch(U.urljoin(base,'/robots.txt'),base,timeout); rp=urllib.robotparser.RobotFileParser();rp.parse(robot['body'].splitlines())
    result['robots']={k:robot[k] for k in ('status','error')}
    result['robots'].update(content=robot['body'] if robot['status']==200 else '',allows_homepage=rp.can_fetch('Googlebot',base) if robot['status']==200 else None,sitemaps=rp.site_maps() or [])
    sm=fetch(U.urljoin(base,'/sitemap.xml'),base,timeout); urls=[];xml_error=sm['error']
    if sm['status']==200 and not xml_error:
        try:urls=parse_sitemap(sm['body'])
        except (ET.ParseError,ValueError) as e:xml_error=str(e)
    result['sitemap']=dict(status=sm['status'],valid_xml=sm['status']==200 and not xml_error,urls=urls,error=xml_error)
    queue=collections.deque(normalize(U.urljoin(base,p)) for p in paths)
    queue.extend(normalize(u) for u in urls if permitted(u,base))
    while queue and len(result['pages'])<max_pages:
        url=queue.popleft()
        if url in result['pages'] or not permitted(url,base):continue
        r=fetch(url,base,timeout)
        if r['status']==200 and not r['error'] and 'text/html' in r['headers'].get('content-type',''):
            r.update(parse_page(r))
            links=[l for l in r['internal_links'] if permitted(l,base)];r['internal_links']=links
            for link in links:
                target=normalize(link)
                if target not in result['pages'] and target not in queue:queue.append(target)
        r.pop('body',None); result['pages'][url]=r
    pages=result['pages'];byfinal={p['final_url']:p for p in pages.values()};lookup={**pages,**byfinal}
    for p in pages.values():
        p['broken_internal_links']=[];p['broken_fragments']=[];p['unchecked_links']=[]
        for link in p.get('internal_links',[]):
            target=lookup.get(normalize(link));frag=U.unquote(U.urlsplit(link).fragment)
            if target is None or target['error']:p['unchecked_links'].append(link)
            elif target['status'] in (404,410):p['broken_internal_links'].append(link)
            elif target['status']==200 and frag and 'ids' in target and frag not in target['ids']:p['broken_fragments'].append(link)
    duplicates={}
    for field in ('title','description'):
        groups=collections.defaultdict(list)
        for u,p in pages.items():
            if p.get(field) and not p['redirects']:groups[p[field]].append(u)
        duplicates[field]={text:us for text,us in groups.items() if len(us)>1}
    result['summary']=dict(pages=len(pages),noindex=sum(p.get('is_noindex',False) for p in pages.values()),
        broken_links=sum(len(p['broken_internal_links']) for p in pages.values()),broken_fragments=sum(len(p['broken_fragments']) for p in pages.values()),
        errors=sum(bool(p['error']) for p in pages.values()),duplicates=duplicates)
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--base-url',required=True);p.add_argument('--output',required=True)
    p.add_argument('--max-pages',type=int,default=12);p.add_argument('--timeout',type=int,default=15);p.add_argument('--paths',default='/');args=p.parse_args()
    if not 1<=args.max_pages<=30 or not 1<=args.timeout<=30:p.error('max-pages must be 1..30 and timeout 1..30')
    try:
        paths=[x.strip() for x in args.paths.split(',') if x.strip()]
        if any(not x.startswith('/') or x.startswith('//') for x in paths):raise ValueError('paths must be relative absolute paths, not hosts')
        result=audit(args.base_url,args.max_pages,args.timeout,paths)
        with open(args.output,'w',encoding='utf-8') as f:json.dump(result,f,ensure_ascii=False,indent=2)
        print(json.dumps(result['summary'],ensure_ascii=True));print('Report:',args.output)
        return 0
    except Exception as e:print('FATAL:',str(e),file=sys.stderr);return 2

if __name__=='__main__':sys.exit(main())
