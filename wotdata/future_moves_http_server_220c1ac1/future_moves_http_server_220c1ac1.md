# future.moves.http.server runtime API

- Module: future.moves.http.server
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:19Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### future.moves.http.server

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseHTTPRequestHandler", 
    "CGIHTTPRequestHandler", 
    "HTTPServer", 
    "PY3", 
    "SimpleHTTPRequestHandler", 
    "_url_collapse_path", 
    "absolute_import"
  ]
}

### future.moves.http.server.BaseHTTPRequestHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "MessageClass", 
    "address_string", 
    "date_time_string", 
    "default_request_version", 
    "end_headers", 
    "error_content_type", 
    "error_message_format", 
    "handle", 
    "handle_one_request", 
    "log_date_time_string", 
    "log_error", 
    "log_message", 
    "log_request", 
    "monthname", 
    "parse_request", 
    "protocol_version", 
    "responses", 
    "send_error", 
    "send_header", 
    "send_response", 
    "server_version", 
    "sys_version", 
    "version_string", 
    "weekdayname"
  ], 
  "bases": [
    "SocketServer.StreamRequestHandler"
  ]
}

### future.moves.http.server.BaseHTTPRequestHandler.address_string

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.BaseHTTPRequestHandler"
}

### future.moves.http.server.BaseHTTPRequestHandler.date_time_string

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.BaseHTTPRequestHandler"
}

### future.moves.http.server.BaseHTTPRequestHandler.end_headers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.BaseHTTPRequestHandler"
}

### future.moves.http.server.BaseHTTPRequestHandler.handle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.BaseHTTPRequestHandler"
}

### future.moves.http.server.BaseHTTPRequestHandler.handle_one_request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.BaseHTTPRequestHandler"
}

### future.moves.http.server.BaseHTTPRequestHandler.log_date_time_string

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.BaseHTTPRequestHandler"
}

### future.moves.http.server.BaseHTTPRequestHandler.log_error

- Kind: method
- Signature: (self, format, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.BaseHTTPRequestHandler"
}

### future.moves.http.server.BaseHTTPRequestHandler.log_message

- Kind: method
- Signature: (self, format, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.BaseHTTPRequestHandler"
}

### future.moves.http.server.BaseHTTPRequestHandler.log_request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.BaseHTTPRequestHandler"
}

### future.moves.http.server.BaseHTTPRequestHandler.parse_request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.BaseHTTPRequestHandler"
}

### future.moves.http.server.BaseHTTPRequestHandler.send_error

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.BaseHTTPRequestHandler"
}

### future.moves.http.server.BaseHTTPRequestHandler.send_header

- Kind: method
- Signature: (self, keyword, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.BaseHTTPRequestHandler"
}

### future.moves.http.server.BaseHTTPRequestHandler.send_response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.BaseHTTPRequestHandler"
}

### future.moves.http.server.BaseHTTPRequestHandler.version_string

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.BaseHTTPRequestHandler"
}

### future.moves.http.server.CGIHTTPRequestHandler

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

### future.moves.http.server.CGIHTTPRequestHandler.do_POST

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.CGIHTTPRequestHandler"
}

### future.moves.http.server.CGIHTTPRequestHandler.is_cgi

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.CGIHTTPRequestHandler"
}

### future.moves.http.server.CGIHTTPRequestHandler.is_executable

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.CGIHTTPRequestHandler"
}

### future.moves.http.server.CGIHTTPRequestHandler.is_python

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.CGIHTTPRequestHandler"
}

### future.moves.http.server.CGIHTTPRequestHandler.run_cgi

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.CGIHTTPRequestHandler"
}

### future.moves.http.server.CGIHTTPRequestHandler.send_head

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.CGIHTTPRequestHandler"
}

### future.moves.http.server.HTTPServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "allow_reuse_address", 
    "server_bind"
  ], 
  "bases": [
    "SocketServer.TCPServer"
  ]
}

### future.moves.http.server.HTTPServer.server_bind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.HTTPServer"
}

### future.moves.http.server.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.moves.http.server.SimpleHTTPRequestHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### future.moves.http.server.SimpleHTTPRequestHandler.copyfile

- Kind: method
- Signature: (self, source, outputfile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.SimpleHTTPRequestHandler"
}

### future.moves.http.server.SimpleHTTPRequestHandler.do_GET

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.SimpleHTTPRequestHandler"
}

### future.moves.http.server.SimpleHTTPRequestHandler.do_HEAD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.SimpleHTTPRequestHandler"
}

### future.moves.http.server.SimpleHTTPRequestHandler.guess_type

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.SimpleHTTPRequestHandler"
}

### future.moves.http.server.SimpleHTTPRequestHandler.list_directory

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.SimpleHTTPRequestHandler"
}

### future.moves.http.server.SimpleHTTPRequestHandler.send_head

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.SimpleHTTPRequestHandler"
}

### future.moves.http.server.SimpleHTTPRequestHandler.translate_path

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.http.server.SimpleHTTPRequestHandler"
}

### future.moves.http.server._url_collapse_path

- Kind: function
- Signature: (path)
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

- future.moves.http.server.BaseHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.BaseHTTPRequestHandler.address_string (Runtime class dictionary)
- future.moves.http.server.BaseHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.BaseHTTPRequestHandler.date_time_string (Runtime class dictionary)
- future.moves.http.server.BaseHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.BaseHTTPRequestHandler.end_headers (Runtime class dictionary)
- future.moves.http.server.BaseHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.BaseHTTPRequestHandler.handle (Runtime class dictionary)
- future.moves.http.server.BaseHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.BaseHTTPRequestHandler.handle_one_request (Runtime class dictionary)
- future.moves.http.server.BaseHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.BaseHTTPRequestHandler.log_date_time_string (Runtime class dictionary)
- future.moves.http.server.BaseHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.BaseHTTPRequestHandler.log_error (Runtime class dictionary)
- future.moves.http.server.BaseHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.BaseHTTPRequestHandler.log_message (Runtime class dictionary)
- future.moves.http.server.BaseHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.BaseHTTPRequestHandler.log_request (Runtime class dictionary)
- future.moves.http.server.BaseHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.BaseHTTPRequestHandler.parse_request (Runtime class dictionary)
- future.moves.http.server.BaseHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.BaseHTTPRequestHandler.send_error (Runtime class dictionary)
- future.moves.http.server.BaseHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.BaseHTTPRequestHandler.send_header (Runtime class dictionary)
- future.moves.http.server.BaseHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.BaseHTTPRequestHandler.send_response (Runtime class dictionary)
- future.moves.http.server.BaseHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.BaseHTTPRequestHandler.version_string (Runtime class dictionary)
- future.moves.http.server.BaseHTTPRequestHandler — INHERITS → SocketServer.StreamRequestHandler (Runtime class __bases__)
- future.moves.http.server.CGIHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.CGIHTTPRequestHandler.do_POST (Runtime class dictionary)
- future.moves.http.server.CGIHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.CGIHTTPRequestHandler.is_cgi (Runtime class dictionary)
- future.moves.http.server.CGIHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.CGIHTTPRequestHandler.is_executable (Runtime class dictionary)
- future.moves.http.server.CGIHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.CGIHTTPRequestHandler.is_python (Runtime class dictionary)
- future.moves.http.server.CGIHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.CGIHTTPRequestHandler.run_cgi (Runtime class dictionary)
- future.moves.http.server.CGIHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.CGIHTTPRequestHandler.send_head (Runtime class dictionary)
- future.moves.http.server.CGIHTTPRequestHandler — INHERITS → SimpleHTTPServer.SimpleHTTPRequestHandler (Runtime class __bases__)
- future.moves.http.server.HTTPServer — DECLARES_METHOD → future.moves.http.server.HTTPServer.server_bind (Runtime class dictionary)
- future.moves.http.server.HTTPServer — INHERITS → SocketServer.TCPServer (Runtime class __bases__)
- future.moves.http.server.SimpleHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.SimpleHTTPRequestHandler.copyfile (Runtime class dictionary)
- future.moves.http.server.SimpleHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.SimpleHTTPRequestHandler.do_GET (Runtime class dictionary)
- future.moves.http.server.SimpleHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.SimpleHTTPRequestHandler.do_HEAD (Runtime class dictionary)
- future.moves.http.server.SimpleHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.SimpleHTTPRequestHandler.guess_type (Runtime class dictionary)
- future.moves.http.server.SimpleHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.SimpleHTTPRequestHandler.list_directory (Runtime class dictionary)
- future.moves.http.server.SimpleHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.SimpleHTTPRequestHandler.send_head (Runtime class dictionary)
- future.moves.http.server.SimpleHTTPRequestHandler — DECLARES_METHOD → future.moves.http.server.SimpleHTTPRequestHandler.translate_path (Runtime class dictionary)
- future.moves.http.server.SimpleHTTPRequestHandler — INHERITS → BaseHTTPServer.BaseHTTPRequestHandler (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:39Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 32 relationships.
