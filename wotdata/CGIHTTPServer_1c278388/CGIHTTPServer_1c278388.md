# CGIHTTPServer runtime API

- Module: CGIHTTPServer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:21Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### CGIHTTPServer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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
  "attribute_count": 11, 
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
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/CGIHTTPServer.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CGIHTTPServer.CGIHTTPRequestHandler.is_cgi

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/CGIHTTPServer.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CGIHTTPServer.CGIHTTPRequestHandler.is_executable

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/CGIHTTPServer.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CGIHTTPServer.CGIHTTPRequestHandler.is_python

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/CGIHTTPServer.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CGIHTTPServer.CGIHTTPRequestHandler.run_cgi

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/CGIHTTPServer.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CGIHTTPServer.CGIHTTPRequestHandler.send_head

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "CGIHTTPServer.CGIHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/CGIHTTPServer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CGIHTTPServer._url_collapse_path

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/CGIHTTPServer.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CGIHTTPServer.executable

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/CGIHTTPServer.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/CGIHTTPServer.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### CGIHTTPServer.test

- Kind: function
- Signature: (HandlerClass=CGIHTTPServer.CGIHTTPRequestHandler, ServerClass=BaseHTTPServer.HTTPServer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "HandlerClass", 
      "ServerClass"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.classobj>", 
      "<default:__builtin__.classobj>"
    ], 
    "filename": "scripts/common/Lib/CGIHTTPServer.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T11:52:21Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 14 relationships.
