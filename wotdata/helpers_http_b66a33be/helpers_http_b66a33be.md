# helpers.http runtime API

- Module: helpers.http
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:33Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### helpers.http

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BaseHandler", 
    "HTTPError", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "Request", 
    "URLError", 
    "_CLIENT_VERSION", 
    "_DEFAULT_TIMEOUT", 
    "_HAS_DATA_RESPONSE_CODES", 
    "_HttpConnResponse", 
    "_HttpResponse", 
    "_IS_NOT_MODIFIED", 
    "_NotModifiedHandler", 
    "_VALID_RESPONSE", 
    "_VALID_RESPONSE_CODES", 
    "_getClientVersion", 
    "absolute_import", 
    "addinfourl", 
    "build_opener", 
    "feedparser", 
    "formatdate", 
    "getFullClientVersion", 
    "openPage", 
    "openUrl", 
    "parsedate", 
    "time_utils", 
    "url_formatters"
  ]
}

### helpers.http.BaseHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "add_parent", 
    "close", 
    "handler_order"
  ], 
  "bases": []
}

### helpers.http.BaseHandler.add_parent

- Kind: method
- Signature: (self_, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.BaseHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self_", 
      "parent"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.BaseHandler.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.BaseHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.HTTPError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_HTTPError__super_init", 
    "info", 
    "reason"
  ], 
  "bases": [
    "urllib2.URLError", 
    "urllib.addinfourl"
  ]
}

### helpers.http.HTTPError._HTTPError__super_init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.HTTPError", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "fp", 
      "headers", 
      "url", 
      "code"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.HTTPError.info

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.HTTPError", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.HTTPError.reason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "helpers.http.HTTPError"
}

### helpers.http.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.http.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.http.Request

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "add_data", 
    "add_header", 
    "add_unredirected_header", 
    "get_data", 
    "get_full_url", 
    "get_header", 
    "get_host", 
    "get_method", 
    "get_origin_req_host", 
    "get_selector", 
    "get_type", 
    "has_data", 
    "has_header", 
    "has_proxy", 
    "header_items", 
    "is_unverifiable", 
    "set_proxy"
  ], 
  "bases": []
}

### helpers.http.Request.add_data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.add_header

- Kind: method
- Signature: (self, key, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "val"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.add_unredirected_header

- Kind: method
- Signature: (self, key, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "val"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.get_data

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.get_full_url

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.get_header

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "header_name", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.get_host

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.get_method

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.get_origin_req_host

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.get_selector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.get_type

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.has_data

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.has_header

- Kind: method
- Signature: (self, header_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "header_name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.has_proxy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.header_items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.is_unverifiable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.Request.set_proxy

- Kind: method
- Signature: (self, host, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.Request", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "host", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.URLError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IOError"
  ]
}

### helpers.http._DEFAULT_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.http._HttpConnResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getCode", 
    "_getHeader", 
    "_readData"
  ], 
  "bases": [
    "helpers.http._HttpResponse"
  ]
}

### helpers.http._HttpConnResponse._getCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http._HttpConnResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http._HttpConnResponse._getHeader

- Kind: method
- Signature: (self, header)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http._HttpConnResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "header"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http._HttpConnResponse._readData

- Kind: method
- Signature: (self, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http._HttpConnResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "response"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http._HttpResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getCode", 
    "_getHeader", 
    "_readData", 
    "getData", 
    "getExpires", 
    "getLastModified", 
    "hasData", 
    "isNotModified", 
    "isValid", 
    "willClose"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.http._HttpResponse._getCode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http._HttpResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http._HttpResponse._getHeader

- Kind: method
- Signature: (self, header)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http._HttpResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "header"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http._HttpResponse._readData

- Kind: method
- Signature: (self, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http._HttpResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "response"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http._HttpResponse.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http._HttpResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http._HttpResponse.getExpires

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http._HttpResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http._HttpResponse.getLastModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http._HttpResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http._HttpResponse.hasData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http._HttpResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http._HttpResponse.isNotModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http._HttpResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http._HttpResponse.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http._HttpResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http._HttpResponse.willClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http._HttpResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http._IS_NOT_MODIFIED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.http._NotModifiedHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "http_error_304"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### helpers.http._NotModifiedHandler.http_error_304

- Kind: method
- Signature: (self, req, fp, code, message, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http._NotModifiedHandler", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "req", 
      "fp", 
      "code", 
      "message", 
      "headers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http._VALID_RESPONSE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.http._getClientVersion

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.addinfourl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getcode", 
    "geturl", 
    "info"
  ], 
  "bases": [
    "urllib.addbase"
  ]
}

### helpers.http.addinfourl.getcode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.addinfourl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.addinfourl.geturl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.addinfourl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.addinfourl.info

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.http.addinfourl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.build_opener

- Kind: function
- Signature: (*handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 7, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### helpers.http.formatdate

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.getFullClientVersion

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.openPage

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "connection", 
      "page", 
      "modified", 
      "agent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.openUrl

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "url", 
      "timeout", 
      "modified", 
      "agent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "10.0", 
      "", 
      ""
    ], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.http.parsedate

- Kind: function
- Signature: (httpDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "httpDate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/http/__init__.py", 
    "first_line": 31, 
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

- helpers.http.BaseHandler — DECLARES_METHOD → helpers.http.BaseHandler.add_parent (Runtime class dictionary)
- helpers.http.BaseHandler — DECLARES_METHOD → helpers.http.BaseHandler.close (Runtime class dictionary)
- helpers.http.HTTPError — DECLARES_METHOD → helpers.http.HTTPError._HTTPError__super_init (Runtime class dictionary)
- helpers.http.HTTPError — DECLARES_METHOD → helpers.http.HTTPError.info (Runtime class dictionary)
- helpers.http.HTTPError — DECLARES_PROPERTY → helpers.http.HTTPError.reason (Runtime property descriptor)
- helpers.http.HTTPError — INHERITS → urllib.addinfourl (Runtime class __bases__)
- helpers.http.HTTPError — INHERITS → urllib2.URLError (Runtime class __bases__)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.add_data (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.add_header (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.add_unredirected_header (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.get_data (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.get_full_url (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.get_header (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.get_host (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.get_method (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.get_origin_req_host (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.get_selector (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.get_type (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.has_data (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.has_header (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.has_proxy (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.header_items (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.is_unverifiable (Runtime class dictionary)
- helpers.http.Request — DECLARES_METHOD → helpers.http.Request.set_proxy (Runtime class dictionary)
- helpers.http.URLError — INHERITS → exceptions.IOError (Runtime class __bases__)
- helpers.http._HttpConnResponse — DECLARES_METHOD → helpers.http._HttpConnResponse._getCode (Runtime class dictionary)
- helpers.http._HttpConnResponse — DECLARES_METHOD → helpers.http._HttpConnResponse._getHeader (Runtime class dictionary)
- helpers.http._HttpConnResponse — DECLARES_METHOD → helpers.http._HttpConnResponse._readData (Runtime class dictionary)
- helpers.http._HttpConnResponse — INHERITS → helpers.http._HttpResponse (Runtime class __bases__)
- helpers.http._HttpResponse — DECLARES_METHOD → helpers.http._HttpResponse._getCode (Runtime class dictionary)
- helpers.http._HttpResponse — DECLARES_METHOD → helpers.http._HttpResponse._getHeader (Runtime class dictionary)
- helpers.http._HttpResponse — DECLARES_METHOD → helpers.http._HttpResponse._readData (Runtime class dictionary)
- helpers.http._HttpResponse — DECLARES_METHOD → helpers.http._HttpResponse.getData (Runtime class dictionary)
- helpers.http._HttpResponse — DECLARES_METHOD → helpers.http._HttpResponse.getExpires (Runtime class dictionary)
- helpers.http._HttpResponse — DECLARES_METHOD → helpers.http._HttpResponse.getLastModified (Runtime class dictionary)
- helpers.http._HttpResponse — DECLARES_METHOD → helpers.http._HttpResponse.hasData (Runtime class dictionary)
- helpers.http._HttpResponse — DECLARES_METHOD → helpers.http._HttpResponse.isNotModified (Runtime class dictionary)
- helpers.http._HttpResponse — DECLARES_METHOD → helpers.http._HttpResponse.isValid (Runtime class dictionary)
- helpers.http._HttpResponse — DECLARES_METHOD → helpers.http._HttpResponse.willClose (Runtime class dictionary)
- helpers.http._HttpResponse — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.http._NotModifiedHandler — DECLARES_METHOD → helpers.http._NotModifiedHandler.http_error_304 (Runtime class dictionary)
- helpers.http._NotModifiedHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- helpers.http.addinfourl — DECLARES_METHOD → helpers.http.addinfourl.getcode (Runtime class dictionary)
- helpers.http.addinfourl — DECLARES_METHOD → helpers.http.addinfourl.geturl (Runtime class dictionary)
- helpers.http.addinfourl — DECLARES_METHOD → helpers.http.addinfourl.info (Runtime class dictionary)
- helpers.http.addinfourl — INHERITS → urllib.addbase (Runtime class __bases__)
- helpers.http — IMPORTS → helpers.feedparser (Runtime module namespace reference)
- helpers.http — IMPORTS → helpers.http.url_formatters (Runtime module namespace reference)
- helpers.http — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:33Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 49 relationships.
