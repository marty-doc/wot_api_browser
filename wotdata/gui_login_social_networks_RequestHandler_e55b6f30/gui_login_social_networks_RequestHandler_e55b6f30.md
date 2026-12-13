# gui.login.social_networks.RequestHandler runtime API

- Module: gui.login.social_networks.RequestHandler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:23Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.login.social_networks.RequestHandler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseHTTPRequestHandler", 
    "GUI_SETTINGS", 
    "RequestHandler", 
    "_TEMPLATE_EMPTY_GIF_BASE64", 
    "base64compat", 
    "httplib", 
    "parse_qsl", 
    "urlparse"
  ]
}

### gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler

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

### gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.address_string

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler"
}

### gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.date_time_string

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler"
}

### gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.end_headers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler"
}

### gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.handle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler"
}

### gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.handle_one_request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler"
}

### gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.log_date_time_string

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler"
}

### gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.log_error

- Kind: method
- Signature: (self, format, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler"
}

### gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.log_message

- Kind: method
- Signature: (self, format, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler"
}

### gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.log_request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler"
}

### gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.parse_request

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler"
}

### gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.send_error

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler"
}

### gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.send_header

- Kind: method
- Signature: (self, keyword, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler"
}

### gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.send_response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler"
}

### gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.version_string

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler"
}

### gui.login.social_networks.RequestHandler.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.login.social_networks.RequestHandler.RequestHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_RequestHandler__fetchParams", 
    "do_GET", 
    "log_request", 
    "onLogin", 
    "onLoginWithRedirect"
  ], 
  "bases": [
    "BaseHTTPServer.BaseHTTPRequestHandler"
  ]
}

### gui.login.social_networks.RequestHandler.RequestHandler._RequestHandler__fetchParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.RequestHandler"
}

### gui.login.social_networks.RequestHandler.RequestHandler.do_GET

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.RequestHandler"
}

### gui.login.social_networks.RequestHandler.RequestHandler.log_request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.RequestHandler"
}

### gui.login.social_networks.RequestHandler.RequestHandler.onLogin

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.RequestHandler"
}

### gui.login.social_networks.RequestHandler.RequestHandler.onLoginWithRedirect

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.login.social_networks.RequestHandler.RequestHandler"
}

### gui.login.social_networks.RequestHandler._TEMPLATE_EMPTY_GIF_BASE64

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.login.social_networks.RequestHandler.parse_qsl

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.login.social_networks.RequestHandler.urlparse

- Kind: function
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

- gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.address_string (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.date_time_string (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.end_headers (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.handle (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.handle_one_request (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.log_date_time_string (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.log_error (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.log_message (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.log_request (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.parse_request (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.send_error (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.send_header (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.send_response (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler.version_string (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.BaseHTTPRequestHandler — INHERITS → SocketServer.StreamRequestHandler (Runtime class __bases__)
- gui.login.social_networks.RequestHandler.RequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.RequestHandler._RequestHandler__fetchParams (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.RequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.RequestHandler.do_GET (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.RequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.RequestHandler.log_request (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.RequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.RequestHandler.onLogin (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.RequestHandler — DECLARES_METHOD → gui.login.social_networks.RequestHandler.RequestHandler.onLoginWithRedirect (Runtime class dictionary)
- gui.login.social_networks.RequestHandler.RequestHandler — INHERITS → BaseHTTPServer.BaseHTTPRequestHandler (Runtime class __bases__)
- gui.login.social_networks.RequestHandler — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.login.social_networks.RequestHandler — IMPORTS → httplib (Runtime module namespace reference)
- gui.login.social_networks.RequestHandler — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:23Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 24 relationships.
