"""Mock collector; never makes a live request or changes a public site."""
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright
import json, sys, os
from activate_metrics import PAGES, ENDPOINT

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass

root=Path(sys.argv[1]).resolve()
server=ThreadingHTTPServer(("127.0.0.1",0),partial(Quiet,directory=str(root)))
Thread(target=server.serve_forever,daemon=True).start()
origin=f"http://127.0.0.1:{server.server_port}"
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(**({"executable_path":os.environ["CHROMIUM_PATH"]} if os.environ.get("CHROMIUM_PATH") else {}))
        for width,height in [(390,844),(1280,900)]:
            context=browser.new_context(viewport={"width":width,"height":height},service_workers="block")
            events=[]
            def route(r):
                if r.request.url==ENDPOINT:
                    if r.request.method=="POST": events.append(json.loads(r.request.post_data))
                    r.fulfill(status=204,headers={"Access-Control-Allow-Origin":"*","Access-Control-Allow-Methods":"POST,OPTIONS","Access-Control-Allow-Headers":"Content-Type"})
                elif r.request.url.startswith(origin+"/"):r.continue_()
                else:r.abort()
            context.route("**/*",route)
            page=context.new_page()
            for name in PAGES:
                page.goto(origin+"/"+name,wait_until="domcontentloaded")
                field=page.get_by_role("checkbox",name="Allow optional aggregate traffic measurement")
                field.wait_for()
                assert not field.is_checked(), name
                assert not events,name
            page.goto(origin+"/index.html?utm_campaign=summer-2027&utm_medium=email&private=never-send",wait_until="domcontentloaded")
            field=page.get_by_role("checkbox",name="Allow optional aggregate traffic measurement")
            with page.expect_request(lambda r:r.url==ENDPOINT and r.method=="POST"):
                field.check()
            page.wait_for_timeout(300)
            assert events==[{"event":"page_view","page":"index.html","source":"email","campaign":"summer-2027"}],events
            field.uncheck()
            page.goto(origin+"/graduate-planner.html",wait_until="domcontentloaded")
            assert not field.is_checked()
            page.wait_for_timeout(250)
            assert len(events)==1,events
            assert page.evaluate("Object.keys(localStorage)") == ["digivations-aggregate-consent-v1"]
            print(f"PASS: {width}x{height}: all {len(PAGES)} pages default off; explicit consent sends only four categories; withdrawal persists; mock collector only.")
            context.close()
        browser.close()
finally: server.shutdown()
