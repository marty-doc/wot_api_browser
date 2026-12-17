# http.client runtime API

- Module: http.client
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:23Z
- Symbols: 123
- Resources: 0

## Runtime symbols

### http.client

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    "ACCEPTED", 
    "BAD_GATEWAY", 
    "BAD_REQUEST", 
    "BadStatusLine", 
    "CONFLICT", 
    "CONTINUE", 
    "CREATED", 
    "CannotSendHeader", 
    "CannotSendRequest", 
    "EXPECTATION_FAILED", 
    "FAILED_DEPENDENCY", 
    "FORBIDDEN", 
    "FOUND", 
    "GATEWAY_TIMEOUT", 
    "GONE", 
    "HTTP", 
    "HTTPConnection", 
    "HTTPException", 
    "HTTPMessage", 
    "HTTPResponse", 
    "HTTPSConnection", 
    "HTTPS_PORT", 
    "HTTP_PORT", 
    "HTTP_VERSION_NOT_SUPPORTED", 
    "IM_USED", 
    "INSUFFICIENT_STORAGE", 
    "INTERNAL_SERVER_ERROR", 
    "ImproperConnectionState", 
    "IncompleteRead", 
    "InvalidURL", 
    "LENGTH_REQUIRED", 
    "LOCKED", 
    "LineAndFileWrapper", 
    "LineTooLong", 
    "MAXAMOUNT", 
    "METHOD_NOT_ALLOWED", 
    "MOVED_PERMANENTLY", 
    "MULTIPLE_CHOICES", 
    "MULTI_STATUS", 
    "NON_AUTHORITATIVE_INFORMATION", 
    "NOT_ACCEPTABLE", 
    "NOT_EXTENDED", 
    "NOT_FOUND", 
    "NOT_IMPLEMENTED", 
    "NOT_MODIFIED", 
    "NO_CONTENT", 
    "NotConnected", 
    "OK", 
    "PARTIAL_CONTENT", 
    "PAYMENT_REQUIRED", 
    "PRECONDITION_FAILED", 
    "PROCESSING", 
    "PROXY_AUTHENTICATION_REQUIRED", 
    "REQUESTED_RANGE_NOT_SATISFIABLE", 
    "REQUEST_ENTITY_TOO_LARGE", 
    "REQUEST_TIMEOUT", 
    "REQUEST_URI_TOO_LONG", 
    "RESET_CONTENT", 
    "ResponseNotReady", 
    "SEE_OTHER", 
    "SERVICE_UNAVAILABLE", 
    "SWITCHING_PROTOCOLS", 
    "TEMPORARY_REDIRECT", 
    "UNAUTHORIZED", 
    "UNPROCESSABLE_ENTITY", 
    "UNSUPPORTED_MEDIA_TYPE", 
    "UPGRADE_REQUIRED", 
    "USE_PROXY", 
    "UnimplementedFileMode", 
    "UnknownProtocol", 
    "UnknownTransferEncoding", 
    "_CS_IDLE", 
    "_CS_REQ_SENT", 
    "_CS_REQ_STARTED", 
    "_MAXHEADERS", 
    "_MAXLINE", 
    "_METHODS_EXPECTING_BODY", 
    "_is_illegal_header_value", 
    "_is_legal_header_name", 
    "absolute_import", 
    "error", 
    "responses", 
    "sys"
  ]
}

### http.client.ACCEPTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.BAD_GATEWAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.BAD_REQUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.BadStatusLine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

### http.client.CONFLICT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.CONTINUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.CREATED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.CannotSendHeader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "httplib.ImproperConnectionState"
  ]
}

### http.client.CannotSendRequest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "httplib.ImproperConnectionState"
  ]
}

### http.client.EXPECTATION_FAILED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.FAILED_DEPENDENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.FORBIDDEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.FOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.GATEWAY_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.GONE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.HTTP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_connection_class", 
    "_http_vsn", 
    "_http_vsn_str", 
    "_setup", 
    "close", 
    "connect", 
    "debuglevel", 
    "getfile", 
    "getreply"
  ], 
  "bases": []
}

### http.client.HTTP._setup

- Kind: method
- Signature: (self, conn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTP", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "conn"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTP.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTP", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTP.connect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTP", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "host", 
      "port"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTP.getfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTP", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTP.getreply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTP", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buffering"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_encode_request", 
    "_get_hostport", 
    "_http_vsn", 
    "_http_vsn_str", 
    "_output", 
    "_send_output", 
    "_send_request", 
    "_set_content_length", 
    "_tunnel", 
    "_validate_host", 
    "_validate_path", 
    "auto_open", 
    "close", 
    "connect", 
    "debuglevel", 
    "default_port", 
    "endheaders", 
    "getresponse", 
    "putheader", 
    "putrequest", 
    "request", 
    "response_class", 
    "send", 
    "set_debuglevel", 
    "set_tunnel", 
    "strict"
  ], 
  "bases": []
}

### http.client.HTTPConnection._encode_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "request"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1019, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection._get_hostport

- Kind: method
- Signature: (self, host, port)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "host", 
      "port"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection._output

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection._send_output

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message_body"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection._send_request

- Kind: method
- Signature: (self, method, url, body, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "method", 
      "url", 
      "body", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection._set_content_length

- Kind: method
- Signature: (self, body, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "body", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1084, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection._tunnel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection._validate_host

- Kind: method
- Signature: (self, host)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "host"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection._validate_path

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection.connect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection.endheaders

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message_body"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection.getresponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "buffering"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection.putheader

- Kind: method
- Signature: (self, header, *values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "header"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1045, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### http.client.HTTPConnection.putrequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "method", 
      "url", 
      "skip_host", 
      "skip_accept_encoding"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "method", 
      "url", 
      "body", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection.send

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection.set_debuglevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPConnection.set_tunnel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPConnection", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "host", 
      "port", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### http.client.HTTPMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "addcontinue", 
    "addheader", 
    "readheaders"
  ], 
  "bases": [
    "mimetools.Message"
  ]
}

### http.client.HTTPMessage.addcontinue

- Kind: method
- Signature: (self, key, more)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPMessage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "more"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPMessage.addheader

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPMessage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPMessage.readheaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_check_close", 
    "_read_chunked", 
    "_read_status", 
    "_safe_read", 
    "begin", 
    "close", 
    "fileno", 
    "getheader", 
    "getheaders", 
    "isclosed", 
    "read"
  ], 
  "bases": []
}

### http.client.HTTPResponse._check_close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPResponse._read_chunked

- Kind: method
- Signature: (self, amt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amt"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPResponse._read_status

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPResponse._safe_read

- Kind: method
- Signature: (self, amt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amt"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPResponse.begin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPResponse.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPResponse.fileno

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPResponse.getheader

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPResponse", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPResponse.getheaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPResponse.isclosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPResponse.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amt"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPSConnection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "connect", 
    "default_port"
  ], 
  "bases": [
    "httplib.HTTPConnection"
  ]
}

### http.client.HTTPSConnection.connect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.HTTPSConnection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.HTTPS_PORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.HTTP_PORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.HTTP_VERSION_NOT_SUPPORTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.IM_USED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.INSUFFICIENT_STORAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.INTERNAL_SERVER_ERROR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.ImproperConnectionState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

### http.client.IncompleteRead

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

### http.client.InvalidURL

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

### http.client.LENGTH_REQUIRED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.LOCKED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.LineAndFileWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_done", 
    "read", 
    "readline", 
    "readlines"
  ], 
  "bases": []
}

### http.client.LineAndFileWrapper._done

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.LineAndFileWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.LineAndFileWrapper.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.LineAndFileWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amt"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.LineAndFileWrapper.readline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.LineAndFileWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.LineAndFileWrapper.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "http.client.LineAndFileWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### http.client.LineTooLong

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

### http.client.MAXAMOUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.METHOD_NOT_ALLOWED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.MOVED_PERMANENTLY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.MULTIPLE_CHOICES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.MULTI_STATUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.NON_AUTHORITATIVE_INFORMATION

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### http.client.NOT_ACCEPTABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.NOT_EXTENDED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.NOT_FOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.NOT_IMPLEMENTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.NOT_MODIFIED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.NO_CONTENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.NotConnected

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

### http.client.OK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.PARTIAL_CONTENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.PAYMENT_REQUIRED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.PRECONDITION_FAILED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.PROCESSING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.PROXY_AUTHENTICATION_REQUIRED

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### http.client.REQUESTED_RANGE_NOT_SATISFIABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.REQUEST_ENTITY_TOO_LARGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.REQUEST_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.REQUEST_URI_TOO_LONG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.RESET_CONTENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.ResponseNotReady

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "httplib.ImproperConnectionState"
  ]
}

### http.client.SEE_OTHER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.SERVICE_UNAVAILABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.SWITCHING_PROTOCOLS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.TEMPORARY_REDIRECT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.UNAUTHORIZED

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### http.client.UNPROCESSABLE_ENTITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.UNSUPPORTED_MEDIA_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.UPGRADE_REQUIRED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.USE_PROXY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client.UnimplementedFileMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

### http.client.UnknownProtocol

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

### http.client.UnknownTransferEncoding

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "httplib.HTTPException"
  ]
}

### http.client._CS_IDLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### http.client._CS_REQ_SENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### http.client._CS_REQ_STARTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### http.client._MAXHEADERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client._MAXLINE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### http.client._is_illegal_header_value

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

search(string[, pos[, endpos]]) --> match object or None.
    Scan through string looking for a match, and return a corresponding
    match object instance. Return None if no position in the string matches.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "search(string[, pos[, endpos]]) --> match object or None.\n    Scan through string looking for a match, and return a corresponding\n    match object instance. Return None if no position in the string matches.", 
    "kind": "native_callable"
  }
}

### http.client._is_legal_header_name

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "match(string[, pos[, endpos]]) --> match object or None.\n    Matches zero or more characters at the beginning of the string", 
    "kind": "native_callable"
  }
}

### http.client.error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- http.client.BadStatusLine — INHERITS → httplib.HTTPException (Runtime class __bases__)
- http.client.CannotSendHeader — INHERITS → httplib.ImproperConnectionState (Runtime class __bases__)
- http.client.CannotSendRequest — INHERITS → httplib.ImproperConnectionState (Runtime class __bases__)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection._encode_request (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection._get_hostport (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection._output (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection._send_output (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection._send_request (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection._set_content_length (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection._tunnel (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection._validate_host (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection._validate_path (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection.close (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection.connect (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection.endheaders (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection.getresponse (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection.putheader (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection.putrequest (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection.request (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection.send (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection.set_debuglevel (Runtime class dictionary)
- http.client.HTTPConnection — DECLARES_METHOD → http.client.HTTPConnection.set_tunnel (Runtime class dictionary)
- http.client.HTTPException — INHERITS → exceptions.Exception (Runtime class __bases__)
- http.client.HTTPMessage — DECLARES_METHOD → http.client.HTTPMessage.addcontinue (Runtime class dictionary)
- http.client.HTTPMessage — DECLARES_METHOD → http.client.HTTPMessage.addheader (Runtime class dictionary)
- http.client.HTTPMessage — DECLARES_METHOD → http.client.HTTPMessage.readheaders (Runtime class dictionary)
- http.client.HTTPMessage — INHERITS → mimetools.Message (Runtime class __bases__)
- http.client.HTTPResponse — DECLARES_METHOD → http.client.HTTPResponse._check_close (Runtime class dictionary)
- http.client.HTTPResponse — DECLARES_METHOD → http.client.HTTPResponse._read_chunked (Runtime class dictionary)
- http.client.HTTPResponse — DECLARES_METHOD → http.client.HTTPResponse._read_status (Runtime class dictionary)
- http.client.HTTPResponse — DECLARES_METHOD → http.client.HTTPResponse._safe_read (Runtime class dictionary)
- http.client.HTTPResponse — DECLARES_METHOD → http.client.HTTPResponse.begin (Runtime class dictionary)
- http.client.HTTPResponse — DECLARES_METHOD → http.client.HTTPResponse.close (Runtime class dictionary)
- http.client.HTTPResponse — DECLARES_METHOD → http.client.HTTPResponse.fileno (Runtime class dictionary)
- http.client.HTTPResponse — DECLARES_METHOD → http.client.HTTPResponse.getheader (Runtime class dictionary)
- http.client.HTTPResponse — DECLARES_METHOD → http.client.HTTPResponse.getheaders (Runtime class dictionary)
- http.client.HTTPResponse — DECLARES_METHOD → http.client.HTTPResponse.isclosed (Runtime class dictionary)
- http.client.HTTPResponse — DECLARES_METHOD → http.client.HTTPResponse.read (Runtime class dictionary)
- http.client.HTTPSConnection — DECLARES_METHOD → http.client.HTTPSConnection.connect (Runtime class dictionary)
- http.client.HTTPSConnection — INHERITS → httplib.HTTPConnection (Runtime class __bases__)
- http.client.HTTP — DECLARES_METHOD → http.client.HTTP._setup (Runtime class dictionary)
- http.client.HTTP — DECLARES_METHOD → http.client.HTTP.close (Runtime class dictionary)
- http.client.HTTP — DECLARES_METHOD → http.client.HTTP.connect (Runtime class dictionary)
- http.client.HTTP — DECLARES_METHOD → http.client.HTTP.getfile (Runtime class dictionary)
- http.client.HTTP — DECLARES_METHOD → http.client.HTTP.getreply (Runtime class dictionary)
- http.client.ImproperConnectionState — INHERITS → httplib.HTTPException (Runtime class __bases__)
- http.client.IncompleteRead — INHERITS → httplib.HTTPException (Runtime class __bases__)
- http.client.InvalidURL — INHERITS → httplib.HTTPException (Runtime class __bases__)
- http.client.LineAndFileWrapper — DECLARES_METHOD → http.client.LineAndFileWrapper._done (Runtime class dictionary)
- http.client.LineAndFileWrapper — DECLARES_METHOD → http.client.LineAndFileWrapper.read (Runtime class dictionary)
- http.client.LineAndFileWrapper — DECLARES_METHOD → http.client.LineAndFileWrapper.readline (Runtime class dictionary)
- http.client.LineAndFileWrapper — DECLARES_METHOD → http.client.LineAndFileWrapper.readlines (Runtime class dictionary)
- http.client.LineTooLong — INHERITS → httplib.HTTPException (Runtime class __bases__)
- http.client.NotConnected — INHERITS → httplib.HTTPException (Runtime class __bases__)
- http.client.ResponseNotReady — INHERITS → httplib.ImproperConnectionState (Runtime class __bases__)
- http.client.UnimplementedFileMode — INHERITS → httplib.HTTPException (Runtime class __bases__)
- http.client.UnknownProtocol — INHERITS → httplib.HTTPException (Runtime class __bases__)
- http.client.UnknownTransferEncoding — INHERITS → httplib.HTTPException (Runtime class __bases__)
- http.client.error — INHERITS → exceptions.Exception (Runtime class __bases__)
- http.client — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:23Z | runtime_introspection | Read-only REPL inventory: 123 symbols and 60 relationships.
