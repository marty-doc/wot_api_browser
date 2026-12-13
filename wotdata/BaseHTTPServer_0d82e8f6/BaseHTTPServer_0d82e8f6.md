# BaseHTTPServer runtime API

- Module: BaseHTTPServer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:42Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### BaseHTTPServer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### BaseHTTPServer.BaseHTTPRequestHandler.address_string

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

### BaseHTTPServer.BaseHTTPRequestHandler.date_time_string

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

### BaseHTTPServer.BaseHTTPRequestHandler.end_headers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

### BaseHTTPServer.BaseHTTPRequestHandler.handle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

### BaseHTTPServer.BaseHTTPRequestHandler.handle_one_request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

### BaseHTTPServer.BaseHTTPRequestHandler.log_date_time_string

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

### BaseHTTPServer.BaseHTTPRequestHandler.log_error

- Kind: method
- Signature: (self, format, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

### BaseHTTPServer.BaseHTTPRequestHandler.log_message

- Kind: method
- Signature: (self, format, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

### BaseHTTPServer.BaseHTTPRequestHandler.log_request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

### BaseHTTPServer.BaseHTTPRequestHandler.parse_request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

### BaseHTTPServer.BaseHTTPRequestHandler.send_error

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

### BaseHTTPServer.BaseHTTPRequestHandler.send_header

- Kind: method
- Signature: (self, keyword, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

### BaseHTTPServer.BaseHTTPRequestHandler.send_response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
}

### BaseHTTPServer.BaseHTTPRequestHandler.version_string

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BaseHTTPServer.BaseHTTPRequestHandler"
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
  "attribute_count": 4, 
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
  "owner_class": "BaseHTTPServer.HTTPServer"
}

### BaseHTTPServer._quote_html

- Kind: function
- Signature: (html)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### BaseHTTPServer.catch_warnings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "callable": true
}

### BaseHTTPServer.test

- Kind: function
- Signature: (HandlerClass=BaseHTTPServer.BaseHTTPRequestHandler, ServerClass=BaseHTTPServer.HTTPServer, protocol=HTTP/1.0)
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

- 2026-12-12T22:37:42Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 23 relationships.
