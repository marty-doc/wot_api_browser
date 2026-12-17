# BaseHTTPServer runtime API

- Module: BaseHTTPServer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:24Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### BaseHTTPServer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseHTTPRequestHandler", 
    "DEFAULT_ERROR_CONTENT_TYPE", 
    "DEFAULT_ERROR_MESSAGE", 
    "HTTPServer", 
    "SocketServer", 
    "_quote_html", 
    "catch_warnings", 
    "filterwarnings", 
    "mimetools", 
    "socket", 
    "sys", 
    "test", 
    "time"
  ]
}

### BaseHTTPServer.BaseHTTPRequestHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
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

### BaseHTTPServer.BaseHTTPRequestHandler.address_string

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BaseHTTPServer.BaseHTTPRequestHandler.date_time_string

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timestamp"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BaseHTTPServer.BaseHTTPRequestHandler.end_headers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BaseHTTPServer.BaseHTTPRequestHandler.handle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BaseHTTPServer.BaseHTTPRequestHandler.handle_one_request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BaseHTTPServer.BaseHTTPRequestHandler.log_date_time_string

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BaseHTTPServer.BaseHTTPRequestHandler.log_error

- Kind: method
- Signature: (self, format, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "format"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### BaseHTTPServer.BaseHTTPRequestHandler.log_message

- Kind: method
- Signature: (self, format, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "format"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### BaseHTTPServer.BaseHTTPRequestHandler.log_request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-", 
      "-"
    ], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BaseHTTPServer.BaseHTTPRequestHandler.parse_request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BaseHTTPServer.BaseHTTPRequestHandler.send_error

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BaseHTTPServer.BaseHTTPRequestHandler.send_header

- Kind: method
- Signature: (self, keyword, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "keyword", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BaseHTTPServer.BaseHTTPRequestHandler.send_response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BaseHTTPServer.BaseHTTPRequestHandler.version_string

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BaseHTTPServer.DEFAULT_ERROR_CONTENT_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### BaseHTTPServer.DEFAULT_ERROR_MESSAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### BaseHTTPServer.HTTPServer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "allow_reuse_address", 
    "server_bind"
  ], 
  "bases": [
    "SocketServer.TCPServer"
  ]
}

### BaseHTTPServer.HTTPServer.server_bind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.HTTPServer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BaseHTTPServer._quote_html

- Kind: function
- Signature: (html)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "html"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BaseHTTPServer.catch_warnings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### BaseHTTPServer.filterwarnings

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "action", 
      "message", 
      "category", 
      "module", 
      "lineno", 
      "append"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.type>", 
      "", 
      "0", 
      "0"
    ], 
    "filename": "scripts/common/Lib/warnings.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BaseHTTPServer.test

- Kind: function
- Signature: (HandlerClass=BaseHTTPServer.BaseHTTPRequestHandler, ServerClass=BaseHTTPServer.HTTPServer, protocol=HTTP/1.0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "HandlerClass", 
      "ServerClass", 
      "protocol"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.classobj>", 
      "<default:__builtin__.classobj>", 
      "HTTP/1.0"
    ], 
    "filename": "scripts/common/Lib/BaseHTTPServer.py", 
    "first_line": 590, 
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

- BaseHTTPServer.BaseHTTPRequestHandler — DECLARES_METHOD → BaseHTTPServer.BaseHTTPRequestHandler.address_string (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler — DECLARES_METHOD → BaseHTTPServer.BaseHTTPRequestHandler.date_time_string (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler — DECLARES_METHOD → BaseHTTPServer.BaseHTTPRequestHandler.end_headers (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler — DECLARES_METHOD → BaseHTTPServer.BaseHTTPRequestHandler.handle (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler — DECLARES_METHOD → BaseHTTPServer.BaseHTTPRequestHandler.handle_one_request (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler — DECLARES_METHOD → BaseHTTPServer.BaseHTTPRequestHandler.log_date_time_string (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler — DECLARES_METHOD → BaseHTTPServer.BaseHTTPRequestHandler.log_error (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler — DECLARES_METHOD → BaseHTTPServer.BaseHTTPRequestHandler.log_message (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler — DECLARES_METHOD → BaseHTTPServer.BaseHTTPRequestHandler.log_request (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler — DECLARES_METHOD → BaseHTTPServer.BaseHTTPRequestHandler.parse_request (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler — DECLARES_METHOD → BaseHTTPServer.BaseHTTPRequestHandler.send_error (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler — DECLARES_METHOD → BaseHTTPServer.BaseHTTPRequestHandler.send_header (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler — DECLARES_METHOD → BaseHTTPServer.BaseHTTPRequestHandler.send_response (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler — DECLARES_METHOD → BaseHTTPServer.BaseHTTPRequestHandler.version_string (Runtime class dictionary)
- BaseHTTPServer.BaseHTTPRequestHandler — INHERITS → SocketServer.StreamRequestHandler (Runtime class __bases__)
- BaseHTTPServer.HTTPServer — DECLARES_METHOD → BaseHTTPServer.HTTPServer.server_bind (Runtime class dictionary)
- BaseHTTPServer.HTTPServer — INHERITS → SocketServer.TCPServer (Runtime class __bases__)
- BaseHTTPServer.catch_warnings — INHERITS → __builtin__.object (Runtime class __bases__)
- BaseHTTPServer — IMPORTS → SocketServer (Runtime module namespace reference)
- BaseHTTPServer — IMPORTS → mimetools (Runtime module namespace reference)
- BaseHTTPServer — IMPORTS → socket (Runtime module namespace reference)
- BaseHTTPServer — IMPORTS → sys (Runtime module namespace reference)
- BaseHTTPServer — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:24Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 23 relationships.
