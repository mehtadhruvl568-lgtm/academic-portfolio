"""Apply a GitHub-authenticated owner edit without executing user-provided text."""
import json, os
from pathlib import Path
from urllib.parse import urlparse
from tempfile import NamedTemporaryFile

def validate_url(s):
    if not s: return
    u=urlparse(s)
    if u.scheme=="https" and u.netloc: return
    if not u.scheme and not u.netloc and not s.startswith("/") and ".." not in u.path.split("/") and not s.startswith("#"): return
    raise ValueError("Use an HTTPS URL or a relative file path inside site/.")

def update(profile, inputs):
    operation=inputs.get("operation", "publish only")
    section=inputs.get("section","name")
    if operation=="publish only": return profile
    scalar={"name","role","tagline","affiliation","bio","photo","background","theme","cv"}
    if section in scalar:
        value=inputs.get("value","").strip()
        if operation=="remove": value=""
        if section=="name" and not value: raise ValueError("Name cannot be blank.")
        if section=="theme" and value not in {"waterfront","forest","burgundy","midnight"}:
            raise ValueError("Theme must be waterfront, forest, burgundy, or midnight.")
        if section in {"photo","background","cv"}: validate_url(value)
        profile[section]=value
    elif section in profile["sections"]:
        entries=profile["sections"][section]
        title=inputs.get("title","").strip()
        previous=inputs.get("existing_title","").strip() or title
        if not previous: raise ValueError("Provide the existing title or new title.")
        matches=[i for i,x in enumerate(entries) if x["title"].casefold()==previous.casefold()]
        if operation=="remove":
            if not matches: raise ValueError("No matching item.")
            del entries[matches[0]]
        elif operation=="save":
            if not title: raise ValueError("Provide the desired title.")
            if any(x["title"].casefold()==title.casefold() and i not in matches for i,x in enumerate(entries)): raise ValueError("Title already exists.")
            url=inputs.get("url","").strip()
            validate_url(url)
            item={"title":title,"subtitle":inputs.get("subtitle","").strip(),"detail":inputs.get("value","").strip(),"url":url}
            if matches: entries[matches[0]]=item
            elif inputs.get("existing_title","").strip(): raise ValueError("Existing title not found.")
            else: entries.append(item)
        else: raise ValueError("Invalid operation.")
    else: raise ValueError("Unknown section.")
    return profile

if __name__=="__main__":
    event=json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    if os.environ.get("GITHUB_ACTOR")!="mehtadhruvl568-lgtm" or os.environ.get("GITHUB_REF")!="refs/heads/main":
        raise SystemExit("Only the owner may edit the default branch.")
    path=Path("site/profile.json")
    result=update(json.loads(path.read_text()),event.get("inputs",{}))
    path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
