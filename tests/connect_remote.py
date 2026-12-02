#!/usr/bin/env python3
"""Initialize the Gadget Flow MCP server at https://thegadgetflow.com/mcp and list tools. No secrets.

The public /mcp URL is live in production. The expected serverInfo version (0.2.2) is the live server version, not this plugin package (1.0.0).
"""
import json, sys, urllib.request

URL = "https://thegadgetflow.com/mcp"
PROTOCOL = "2025-11-25"

def post(body, session=None):
    data = json.dumps(body).encode()
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "gadgetflow-mcp-test/1.0",
    }
    if session:
        headers["Mcp-Session-Id"] = session
    req = urllib.request.Request(URL, data=data, headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=60) as resp:
        raw = resp.read()
        ctype = resp.headers.get("content-type", "")
        sid = resp.headers.get("mcp-session-id") or resp.headers.get("Mcp-Session-Id")
        text = raw.decode("utf-8", "replace")
        if not text.strip():
            parsed = None
        elif "text/event-stream" in ctype:
            payload = None
            for line in text.splitlines():
                if line.startswith("data:"):
                    payload = json.loads(line[5:].strip() or "null")
            parsed = payload
        else:
            parsed = json.loads(text)
        return resp.status, sid, parsed

def main():
    status, sid, parsed = post({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": PROTOCOL,
            "capabilities": {},
            "clientInfo": {"name": "gadgetflow-mcp-test", "version": "1.0"},
        },
    })
    result = (parsed or {}).get("result") or {}
    info = result.get("serverInfo") or {}
    out = {
        "initialize_http": status,
        "session_id_present": bool(sid),
        "protocolVersion": result.get("protocolVersion"),
        "serverInfo": info,
        "instructions": result.get("instructions"),
    }
    try:
        post({"jsonrpc": "2.0", "method": "notifications/initialized"}, session=sid)
        out["initialized_notification"] = "sent"
    except Exception as e:
        out["initialized_notification"] = f"error: {e}"

    st2, _, listed = post({
        "jsonrpc": "2.0",
        "id": 2,
        "method": "tools/list",
        "params": {},
    }, session=sid)
    tools = ((listed or {}).get("result") or {}).get("tools") or []
    out["tools_list_http"] = st2
    out["tools"] = [
        {
            "name": t.get("name"),
            "title": t.get("title"),
            "readOnlyHint": (t.get("annotations") or {}).get("readOnlyHint"),
        }
        for t in tools
    ]
    print(json.dumps(out, indent=2))
    ok = (
        status == 200
        and info.get("name") == "GadgetFlow (public)"
        and info.get("version") == "0.2.2"
        and len(tools) == 7
    )
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
