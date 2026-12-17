# httplib runtime API

- Module: httplib
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:25Z
- Symbols: 130
- Resources: 0

## Runtime symbols

### httplib

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 95, 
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
    "FakeSocket", 
    "GATEWAY_TIMEOUT", 
    "GONE", 
    "HTTP", 
    "HTTPConnection", 
    "HTTPException", 
    "HTTPMessage", 
    "HTTPResponse", 
    "HTTPS", 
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
    "StringIO", 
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
    "_UNKNOWN", 
    "_contains_disallowed_url_pchar_re", 
    "_is_illegal_header_value", 
    "_is_legal_header_name", 
    "array", 
    "error", 
    "mimetools", 
    "os", 
    "py3kwarning", 
    "re", 
    "responses", 
    "socket", 
    "ssl", 
    "urlsplit", 
    "warnings"
  ]
}

### httplib.ACCEPTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.BAD_GATEWAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.BAD_REQUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.BadStatusLine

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

### httplib.CONFLICT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.CONTINUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.CREATED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.CannotSendHeader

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

### httplib.CannotSendRequest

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

### httplib.EXPECTATION_FAILED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.FAILED_DEPENDENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.FORBIDDEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.FOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.FakeSocket

- Kind: function
- Signature: (sock, sslobj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sock", 
      "sslobj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/httplib.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### httplib.GATEWAY_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.GONE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.HTTP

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

### httplib.HTTP._setup

- Kind: method
- Signature: (self, conn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTP", 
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

### httplib.HTTP.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTP", 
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

### httplib.HTTP.connect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTP", 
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

### httplib.HTTP.getfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTP", 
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

### httplib.HTTP.getreply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTP", 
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

### httplib.HTTPConnection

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

### httplib.HTTPConnection._encode_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection._get_hostport

- Kind: method
- Signature: (self, host, port)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection._output

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection._send_output

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection._send_request

- Kind: method
- Signature: (self, method, url, body, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection._set_content_length

- Kind: method
- Signature: (self, body, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection._tunnel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection._validate_host

- Kind: method
- Signature: (self, host)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection._validate_path

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection.connect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection.endheaders

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection.getresponse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection.putheader

- Kind: method
- Signature: (self, header, *values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection.putrequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection.send

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection.set_debuglevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPConnection.set_tunnel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPConnection", 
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

### httplib.HTTPException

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

### httplib.HTTPMessage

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

### httplib.HTTPMessage.addcontinue

- Kind: method
- Signature: (self, key, more)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPMessage", 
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

### httplib.HTTPMessage.addheader

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPMessage", 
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

### httplib.HTTPMessage.readheaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPMessage", 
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

### httplib.HTTPResponse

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

### httplib.HTTPResponse._check_close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPResponse", 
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

### httplib.HTTPResponse._read_chunked

- Kind: method
- Signature: (self, amt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPResponse", 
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

### httplib.HTTPResponse._read_status

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPResponse", 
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

### httplib.HTTPResponse._safe_read

- Kind: method
- Signature: (self, amt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPResponse", 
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

### httplib.HTTPResponse.begin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPResponse", 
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

### httplib.HTTPResponse.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPResponse", 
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

### httplib.HTTPResponse.fileno

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPResponse", 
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

### httplib.HTTPResponse.getheader

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPResponse", 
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

### httplib.HTTPResponse.getheaders

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPResponse", 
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

### httplib.HTTPResponse.isclosed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPResponse", 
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

### httplib.HTTPResponse.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPResponse", 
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

### httplib.HTTPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_connection_class"
  ], 
  "bases": [
    "httplib.HTTP"
  ]
}

### httplib.HTTPSConnection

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

### httplib.HTTPSConnection.connect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.HTTPSConnection", 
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

### httplib.HTTPS_PORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.HTTP_PORT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.HTTP_VERSION_NOT_SUPPORTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.IM_USED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.INSUFFICIENT_STORAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.INTERNAL_SERVER_ERROR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.ImproperConnectionState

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

### httplib.IncompleteRead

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

### httplib.InvalidURL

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

### httplib.LENGTH_REQUIRED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.LOCKED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.LineAndFileWrapper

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

### httplib.LineAndFileWrapper._done

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.LineAndFileWrapper", 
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

### httplib.LineAndFileWrapper.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.LineAndFileWrapper", 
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

### httplib.LineAndFileWrapper.readline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.LineAndFileWrapper", 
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

### httplib.LineAndFileWrapper.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "httplib.LineAndFileWrapper", 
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

### httplib.LineTooLong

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

### httplib.MAXAMOUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.METHOD_NOT_ALLOWED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.MOVED_PERMANENTLY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.MULTIPLE_CHOICES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.MULTI_STATUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.NON_AUTHORITATIVE_INFORMATION

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### httplib.NOT_ACCEPTABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.NOT_EXTENDED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.NOT_FOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.NOT_IMPLEMENTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.NOT_MODIFIED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.NO_CONTENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.NotConnected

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

### httplib.OK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.PARTIAL_CONTENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.PAYMENT_REQUIRED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.PRECONDITION_FAILED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.PROCESSING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.PROXY_AUTHENTICATION_REQUIRED

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### httplib.REQUESTED_RANGE_NOT_SATISFIABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.REQUEST_ENTITY_TOO_LARGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.REQUEST_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.REQUEST_URI_TOO_LONG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.RESET_CONTENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.ResponseNotReady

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

### httplib.SEE_OTHER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.SERVICE_UNAVAILABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.SWITCHING_PROTOCOLS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.StringIO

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

### httplib.TEMPORARY_REDIRECT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.UNAUTHORIZED

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### httplib.UNPROCESSABLE_ENTITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.UNSUPPORTED_MEDIA_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.UPGRADE_REQUIRED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.USE_PROXY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib.UnimplementedFileMode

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

### httplib.UnknownProtocol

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

### httplib.UnknownTransferEncoding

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

### httplib._CS_IDLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### httplib._CS_REQ_SENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### httplib._CS_REQ_STARTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### httplib._MAXHEADERS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib._MAXLINE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### httplib._UNKNOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### httplib._is_illegal_header_value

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

### httplib._is_legal_header_name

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

### httplib.array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

array(typecode [, initializer]) -> array

Return a new array whose items are restricted by typecode, and
initialized from the optional initializer value, which must be a list,
string or iterable over elements of the appropriate type.

Arrays represent basic values and behave very much like lists, except
the type of objects stored in them is constrained.

Methods:

append() -- append a new item to the end of the array
buffer_info() -- return information giving the current memory info
byteswap() -- byteswap all the items of the array
count() -- return number of occurrences of an object
extend() -- extend array by appending multiple elements from an iterable
fromfile() -- read items from a file object
fromlist() -- append items from the list
fromstring() -- append items from the string
index() -- return index of first occurrence of an object
insert() -- insert a new item into the array at a provided position
pop() -- remove and return item (default last)
read() -- DEPRECATED, use fromfile()
remove() -- remove first occurrence of an object
reverse() -- reverse the order of the items in the array
tofile() -- write all items to a file object
tolist() -- return the array converted to an ordinary list
tostring() -- return the array converted to a string
write() -- DEPRECATED, use tofile()

Attributes:

typecode -- the typecode character used to create the array
itemsize -- the length in bytes of one array item


Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "append", 
    "buffer_info", 
    "byteswap", 
    "count", 
    "extend", 
    "fromfile", 
    "fromlist", 
    "fromstring", 
    "fromunicode", 
    "index", 
    "insert", 
    "itemsize", 
    "pop", 
    "read", 
    "remove", 
    "reverse", 
    "tofile", 
    "tolist", 
    "tostring", 
    "tounicode", 
    "typecode", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### httplib.error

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

### httplib.py3kwarning

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### httplib.urlsplit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "url", 
      "scheme", 
      "allow_fragments"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 187, 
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

- httplib.BadStatusLine — INHERITS → httplib.HTTPException (Runtime class __bases__)
- httplib.CannotSendHeader — INHERITS → httplib.ImproperConnectionState (Runtime class __bases__)
- httplib.CannotSendRequest — INHERITS → httplib.ImproperConnectionState (Runtime class __bases__)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection._encode_request (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection._get_hostport (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection._output (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection._send_output (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection._send_request (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection._set_content_length (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection._tunnel (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection._validate_host (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection._validate_path (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection.close (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection.connect (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection.endheaders (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection.getresponse (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection.putheader (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection.putrequest (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection.request (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection.send (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection.set_debuglevel (Runtime class dictionary)
- httplib.HTTPConnection — DECLARES_METHOD → httplib.HTTPConnection.set_tunnel (Runtime class dictionary)
- httplib.HTTPException — INHERITS → exceptions.Exception (Runtime class __bases__)
- httplib.HTTPMessage — DECLARES_METHOD → httplib.HTTPMessage.addcontinue (Runtime class dictionary)
- httplib.HTTPMessage — DECLARES_METHOD → httplib.HTTPMessage.addheader (Runtime class dictionary)
- httplib.HTTPMessage — DECLARES_METHOD → httplib.HTTPMessage.readheaders (Runtime class dictionary)
- httplib.HTTPMessage — INHERITS → mimetools.Message (Runtime class __bases__)
- httplib.HTTPResponse — DECLARES_METHOD → httplib.HTTPResponse._check_close (Runtime class dictionary)
- httplib.HTTPResponse — DECLARES_METHOD → httplib.HTTPResponse._read_chunked (Runtime class dictionary)
- httplib.HTTPResponse — DECLARES_METHOD → httplib.HTTPResponse._read_status (Runtime class dictionary)
- httplib.HTTPResponse — DECLARES_METHOD → httplib.HTTPResponse._safe_read (Runtime class dictionary)
- httplib.HTTPResponse — DECLARES_METHOD → httplib.HTTPResponse.begin (Runtime class dictionary)
- httplib.HTTPResponse — DECLARES_METHOD → httplib.HTTPResponse.close (Runtime class dictionary)
- httplib.HTTPResponse — DECLARES_METHOD → httplib.HTTPResponse.fileno (Runtime class dictionary)
- httplib.HTTPResponse — DECLARES_METHOD → httplib.HTTPResponse.getheader (Runtime class dictionary)
- httplib.HTTPResponse — DECLARES_METHOD → httplib.HTTPResponse.getheaders (Runtime class dictionary)
- httplib.HTTPResponse — DECLARES_METHOD → httplib.HTTPResponse.isclosed (Runtime class dictionary)
- httplib.HTTPResponse — DECLARES_METHOD → httplib.HTTPResponse.read (Runtime class dictionary)
- httplib.HTTPSConnection — DECLARES_METHOD → httplib.HTTPSConnection.connect (Runtime class dictionary)
- httplib.HTTPSConnection — INHERITS → httplib.HTTPConnection (Runtime class __bases__)
- httplib.HTTPS — INHERITS → httplib.HTTP (Runtime class __bases__)
- httplib.HTTP — DECLARES_METHOD → httplib.HTTP._setup (Runtime class dictionary)
- httplib.HTTP — DECLARES_METHOD → httplib.HTTP.close (Runtime class dictionary)
- httplib.HTTP — DECLARES_METHOD → httplib.HTTP.connect (Runtime class dictionary)
- httplib.HTTP — DECLARES_METHOD → httplib.HTTP.getfile (Runtime class dictionary)
- httplib.HTTP — DECLARES_METHOD → httplib.HTTP.getreply (Runtime class dictionary)
- httplib.ImproperConnectionState — INHERITS → httplib.HTTPException (Runtime class __bases__)
- httplib.IncompleteRead — INHERITS → httplib.HTTPException (Runtime class __bases__)
- httplib.InvalidURL — INHERITS → httplib.HTTPException (Runtime class __bases__)
- httplib.LineAndFileWrapper — DECLARES_METHOD → httplib.LineAndFileWrapper._done (Runtime class dictionary)
- httplib.LineAndFileWrapper — DECLARES_METHOD → httplib.LineAndFileWrapper.read (Runtime class dictionary)
- httplib.LineAndFileWrapper — DECLARES_METHOD → httplib.LineAndFileWrapper.readline (Runtime class dictionary)
- httplib.LineAndFileWrapper — DECLARES_METHOD → httplib.LineAndFileWrapper.readlines (Runtime class dictionary)
- httplib.LineTooLong — INHERITS → httplib.HTTPException (Runtime class __bases__)
- httplib.NotConnected — INHERITS → httplib.HTTPException (Runtime class __bases__)
- httplib.ResponseNotReady — INHERITS → httplib.ImproperConnectionState (Runtime class __bases__)
- httplib.UnimplementedFileMode — INHERITS → httplib.HTTPException (Runtime class __bases__)
- httplib.UnknownProtocol — INHERITS → httplib.HTTPException (Runtime class __bases__)
- httplib.UnknownTransferEncoding — INHERITS → httplib.HTTPException (Runtime class __bases__)
- httplib.array — INHERITS → __builtin__.object (Runtime class __bases__)
- httplib.error — INHERITS → exceptions.Exception (Runtime class __bases__)
- httplib — IMPORTS → mimetools (Runtime module namespace reference)
- httplib — IMPORTS → os (Runtime module namespace reference)
- httplib — IMPORTS → re (Runtime module namespace reference)
- httplib — IMPORTS → socket (Runtime module namespace reference)
- httplib — IMPORTS → ssl (Runtime module namespace reference)
- httplib — IMPORTS → warnings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:25Z | runtime_introspection | Read-only REPL inventory: 130 symbols and 67 relationships.
