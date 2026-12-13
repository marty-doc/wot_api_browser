# CGIHTTPServer runtime API

- Module: CGIHTTPServer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:32Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### CGIHTTPServer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseHTTPServer", 
    "CGIHTTPRequestHandler", 
    "SimpleHTTPServer", 
    "_url_collapse_path", 
    "copy", 
    "executable", 
    "nobody", 
    "nobody_uid", 
    "os", 
    "select", 
    "sys", 
    "test", 
    "urllib"
  ]
}

### CGIHTTPServer.CGIHTTPRequestHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "cgi_directories", 
    "do_POST", 
    "have_fork", 
    "have_popen2", 
    "have_popen3", 
    "is_cgi", 
    "is_executable", 
    "is_python", 
    "rbufsize", 
    "run_cgi", 
    "send_head"
  ], 
  "bases": [
    "SimpleHTTPServer.SimpleHTTPRequestHandler"
  ]
}

### CGIHTTPServer.CGIHTTPRequestHandler.do_POST

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler"
}

### CGIHTTPServer.CGIHTTPRequestHandler.is_cgi

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler"
}

### CGIHTTPServer.CGIHTTPRequestHandler.is_executable

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler"
}

### CGIHTTPServer.CGIHTTPRequestHandler.is_python

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler"
}

### CGIHTTPServer.CGIHTTPRequestHandler.run_cgi

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler"
}

### CGIHTTPServer.CGIHTTPRequestHandler.send_head

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler"
}

### CGIHTTPServer._url_collapse_path

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CGIHTTPServer.executable

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CGIHTTPServer.nobody

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### CGIHTTPServer.nobody_uid

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### CGIHTTPServer.test

- Kind: function
- Signature: (HandlerClass=CGIHTTPServer.CGIHTTPRequestHandler, ServerClass=BaseHTTPServer.HTTPServer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- CGIHTTPServer.CGIHTTPRequestHandler — DECLARES_METHOD → CGIHTTPServer.CGIHTTPRequestHandler.do_POST (Runtime class dictionary)
- CGIHTTPServer.CGIHTTPRequestHandler — DECLARES_METHOD → CGIHTTPServer.CGIHTTPRequestHandler.is_cgi (Runtime class dictionary)
- CGIHTTPServer.CGIHTTPRequestHandler — DECLARES_METHOD → CGIHTTPServer.CGIHTTPRequestHandler.is_executable (Runtime class dictionary)
- CGIHTTPServer.CGIHTTPRequestHandler — DECLARES_METHOD → CGIHTTPServer.CGIHTTPRequestHandler.is_python (Runtime class dictionary)
- CGIHTTPServer.CGIHTTPRequestHandler — DECLARES_METHOD → CGIHTTPServer.CGIHTTPRequestHandler.run_cgi (Runtime class dictionary)
- CGIHTTPServer.CGIHTTPRequestHandler — DECLARES_METHOD → CGIHTTPServer.CGIHTTPRequestHandler.send_head (Runtime class dictionary)
- CGIHTTPServer.CGIHTTPRequestHandler — INHERITS → SimpleHTTPServer.SimpleHTTPRequestHandler (Runtime class __bases__)
- CGIHTTPServer — IMPORTS → BaseHTTPServer (Runtime module namespace reference)
- CGIHTTPServer — IMPORTS → SimpleHTTPServer (Runtime module namespace reference)
- CGIHTTPServer — IMPORTS → copy (Runtime module namespace reference)
- CGIHTTPServer — IMPORTS → os (Runtime module namespace reference)
- CGIHTTPServer — IMPORTS → select (Runtime module namespace reference)
- CGIHTTPServer — IMPORTS → sys (Runtime module namespace reference)
- CGIHTTPServer — IMPORTS → urllib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:32Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 14 relationships.
