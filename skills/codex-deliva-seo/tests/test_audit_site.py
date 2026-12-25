import importlib.util
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

spec=importlib.util.spec_from_file_location('seo_audit',Path(__file__).resolve().parents[1] / 'scripts' / 'audit_site.py');seo=importlib.util.module_from_spec(spec);spec.loader.exec_module(seo)
counts={}
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  counts[self.path]=counts.get(self.path,0)+1
  base=f'http://127.0.0.1:{self.server.server_port}'
  status=200;headers={};body=b''
  if self.path in ('/external','/scheme','/private','/redirect','/loop'):
   status=301;headers['Location']={'/external':f'http://127.0.0.1:{external.server_port}/trap','/scheme':'ftp://127.0.0.1/trap','/private':'/api/trap','/redirect':'/good','/loop':'/loop'}[self.path]
  elif self.path in ('/large','/large404'):
   status=404 if self.path.endswith('404') else 200;body=b'x'*(seo.CAP+2)
  elif self.path=='/robots.txt':body=f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml'.encode()
  elif self.path=='/sitemap.xml':body=f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{base}/</loc></url></urlset>'.encode()
  elif self.path=='/':body=b'<title>Home</title><h1>Hi</h1><a href="/good#ok">good</a><a href="/good#missing">bad fragment</a><a href="/missing">bad page</a><a href="/unchecked">maybe</a>'
  elif self.path=='/good':body=b'<title>Good</title><meta name="robots" content="noindex"><h1 id="ok">Good</h1><script type="application/ld+json">{invalid}</script>'
  elif self.path=='/missing':status=404;body=b'Not Found'
  else:body=b'<title>Other</title>'
  self.send_response(status);self.send_header('Content-Type','text/html');self.send_header('Content-Length',str(len(body)))
  for k,v in headers.items():self.send_header(k,v)
  self.end_headers()
  try:self.wfile.write(body)
  except (BrokenPipeError,ConnectionResetError):pass
external=ThreadingHTTPServer(('127.0.0.1',0),Handler);server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
for s in (external,server):threading.Thread(target=s.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}'
class Checks(unittest.TestCase):
 def test_external_not_requested(self):
  before=counts.get('/trap',0);r=seo.fetch(base+'/external',base,2);self.assertIn('Blocked',r['error']);self.assertEqual(counts.get('/trap',0),before)
 def test_scheme_not_requested(self):self.assertIn('Blocked',seo.fetch(base+'/scheme',base,2)['error'])
 def test_private_redirect_not_requested(self):
  r=seo.fetch(base+'/private',base,2);self.assertIn('Blocked',r['error']);self.assertEqual(counts.get('/api/trap',0),0)
 def test_redirect_and_loop(self):
  r=seo.fetch(base+'/redirect',base,2);self.assertEqual(r['status'],200);self.assertEqual(len(r['redirects']),1);self.assertIn('limit',seo.fetch(base+'/loop',base,2)['error'])
 def test_body_caps_success_and_error(self):
  for path in ('/large','/large404'):
   r=seo.fetch(base+path,base,2);self.assertIn('cap',r['error']);self.assertLessEqual(r['bytes'],seo.CAP+1);self.assertEqual(r['body'],'')
 def test_links_fragments_noindex_jsonld(self):
  r=seo.audit(base+'/',3,2,['/']);self.assertEqual(r['summary']['pages'],3);self.assertEqual(r['summary']['broken_links'],1);self.assertEqual(r['summary']['broken_fragments'],1)
  self.assertIn(base+'/unchecked',r['pages'][base+'/']['unchecked_links']);g=r['pages'][base+'/good'];self.assertTrue(g['is_noindex']);self.assertFalse(g['json_ld_valid'])
 def test_valid_sitemap_and_invalid_xml(self):
  r=seo.audit(base+'/',1,2,['/']);self.assertTrue(r['sitemap']['valid_xml']);self.assertEqual(r['summary']['broken_links'],0)
  for body in ('<broken>','<!DOCTYPE x><urlset/>','<urlset/>'):
   with self.assertRaises(Exception):seo.parse_sitemap(body)
 def test_redirect_alias_is_not_duplicate_content(self):
  r=seo.audit(base+'/',4,2,['/good','/redirect']);self.assertEqual(r['summary']['duplicates']['title'],{})
 def test_strict_origins(self):
  for target in ('http://www.127.0.0.1/','file:///tmp/a','http://user:pass@127.0.0.1/',base+'/api/x'):
   self.assertFalse(seo.permitted(target,base))
  self.assertFalse(seo.permitted(f'http://127.0.0.1:{external.server_port}/',base))
if __name__=='__main__':
 try:unittest.main()
 finally:server.shutdown();external.shutdown()
