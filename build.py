# Builds one tracked page per entry in links.json. Run: python3 build.py
import json, os
KEY = "sb_publishable_znFem3tlw_EvbsNN01QQRA_LD2Wqt1r"
URL = "https://pimhwskthibxkpfjlkfu.supabase.co"
PAGE = """<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>HEP Science trial resources</title>
<style>body{font-family:system-ui,sans-serif;background:#fff;color:#1e213c;display:grid;place-items:center;min-height:100vh;margin:0;padding:16px}a{color:#ef233c}</style></head>
<body><p>Opening the HEP Science trial resources&hellip; <a href="{dest}">Click here if nothing happens.</a></p>
<script>
var dest = "{dest}";
var go = function(){ location.replace(dest); };
try {
  fetch("{url}/rest/v1/hep_trial_opens", {method:"POST", keepalive:true,
    headers:{"apikey":"{key}","Content-Type":"application/json","Prefer":"return=minimal"},
    body: JSON.stringify({school:"{school}", resource:"{resource}", user_agent:navigator.userAgent.slice(0,390)})
  }).finally(go);
  setTimeout(go, 1500);
} catch(e) { go(); }
</script></body></html>"""
links = json.load(open("links.json"))
for slug, v in links.items():
    os.makedirs(slug, exist_ok=True)
    dest = "https://drive.google.com/drive/folders/" + v["folder"]
    html = PAGE.replace("{dest}", dest).replace("{url}", URL).replace("{key}", KEY).replace("{school}", v["school"]).replace("{resource}", v["resource"])
    open(os.path.join(slug, "index.html"), "w").write(html)
    print("built", slug)
