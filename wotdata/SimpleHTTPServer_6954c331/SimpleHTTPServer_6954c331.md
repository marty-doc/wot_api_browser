# SimpleHTTPServer runtime API

- Module: SimpleHTTPServer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:19Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### SimpleHTTPServer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BaseHTTPServer", 
    "SimpleHTTPRequestHandler", 
    "StringIO", 
    "cgi", 
    "mimetypes", 
    "os", 
    "posixpath", 
    "shutil", 
    "sys", 
    "test", 
    "urllib", 
    "urlparse"
  ]
}

### SimpleHTTPServer.SimpleHTTPRequestHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copyfile", 
    "do_GET", 
    "do_HEAD", 
    "extensions_map", 
    "guess_type", 
    "list_directory", 
    "send_head", 
    "server_version", 
    "translate_path"
  ], 
  "bases": [
    "BaseHTTPServer.BaseHTTPRequestHandler"
  ]
}

### SimpleHTTPServer.SimpleHTTPRequestHandler.copyfile

- Kind: method
- Signature: (self, source, outputfile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimpleHTTPServer.SimpleHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "source", 
      "outputfile"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SimpleHTTPServer.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimpleHTTPServer.SimpleHTTPRequestHandler.do_GET

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimpleHTTPServer.SimpleHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SimpleHTTPServer.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimpleHTTPServer.SimpleHTTPRequestHandler.do_HEAD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimpleHTTPServer.SimpleHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SimpleHTTPServer.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimpleHTTPServer.SimpleHTTPRequestHandler.guess_type

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimpleHTTPServer.SimpleHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SimpleHTTPServer.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimpleHTTPServer.SimpleHTTPRequestHandler.list_directory

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimpleHTTPServer.SimpleHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SimpleHTTPServer.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimpleHTTPServer.SimpleHTTPRequestHandler.send_head

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimpleHTTPServer.SimpleHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SimpleHTTPServer.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimpleHTTPServer.SimpleHTTPRequestHandler.translate_path

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "SimpleHTTPServer.SimpleHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/SimpleHTTPServer.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### SimpleHTTPServer.StringIO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

StringIO([s]) -- Return a StringIO-like stream for reading or writing

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "StringIO([s]) -- Return a StringIO-like stream for reading or writing", 
    "kind": "native_callable"
  }
}

### SimpleHTTPServer.test

- Kind: function
- Signature: (HandlerClass=SimpleHTTPServer.SimpleHTTPRequestHandler, ServerClass=BaseHTTPServer.HTTPServer)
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
    "filename": "scripts/common/Lib/SimpleHTTPServer.py", 
    "first_line": 229, 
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

- SimpleHTTPServer.SimpleHTTPRequestHandler — DECLARES_METHOD → SimpleHTTPServer.SimpleHTTPRequestHandler.copyfile (Runtime class dictionary)
- SimpleHTTPServer.SimpleHTTPRequestHandler — DECLARES_METHOD → SimpleHTTPServer.SimpleHTTPRequestHandler.do_GET (Runtime class dictionary)
- SimpleHTTPServer.SimpleHTTPRequestHandler — DECLARES_METHOD → SimpleHTTPServer.SimpleHTTPRequestHandler.do_HEAD (Runtime class dictionary)
- SimpleHTTPServer.SimpleHTTPRequestHandler — DECLARES_METHOD → SimpleHTTPServer.SimpleHTTPRequestHandler.guess_type (Runtime class dictionary)
- SimpleHTTPServer.SimpleHTTPRequestHandler — DECLARES_METHOD → SimpleHTTPServer.SimpleHTTPRequestHandler.list_directory (Runtime class dictionary)
- SimpleHTTPServer.SimpleHTTPRequestHandler — DECLARES_METHOD → SimpleHTTPServer.SimpleHTTPRequestHandler.send_head (Runtime class dictionary)
- SimpleHTTPServer.SimpleHTTPRequestHandler — DECLARES_METHOD → SimpleHTTPServer.SimpleHTTPRequestHandler.translate_path (Runtime class dictionary)
- SimpleHTTPServer.SimpleHTTPRequestHandler — INHERITS → BaseHTTPServer.BaseHTTPRequestHandler (Runtime class __bases__)
- SimpleHTTPServer — IMPORTS → BaseHTTPServer (Runtime module namespace reference)
- SimpleHTTPServer — IMPORTS → cgi (Runtime module namespace reference)
- SimpleHTTPServer — IMPORTS → mimetypes (Runtime module namespace reference)
- SimpleHTTPServer — IMPORTS → os (Runtime module namespace reference)
- SimpleHTTPServer — IMPORTS → posixpath (Runtime module namespace reference)
- SimpleHTTPServer — IMPORTS → shutil (Runtime module namespace reference)
- SimpleHTTPServer — IMPORTS → sys (Runtime module namespace reference)
- SimpleHTTPServer — IMPORTS → urllib (Runtime module namespace reference)
- SimpleHTTPServer — IMPORTS → urlparse (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:19Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 17 relationships.
