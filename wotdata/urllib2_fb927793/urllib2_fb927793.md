# urllib2 runtime API

- Module: urllib2
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:08Z
- Symbols: 141
- Resources: 0

## Runtime symbols

### urllib2

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 71, 
  "attribute_names": [
    "AbstractBasicAuthHandler", 
    "AbstractDigestAuthHandler", 
    "AbstractHTTPHandler", 
    "BaseHandler", 
    "CacheFTPHandler", 
    "FTPHandler", 
    "FileHandler", 
    "HTTPBasicAuthHandler", 
    "HTTPCookieProcessor", 
    "HTTPDefaultErrorHandler", 
    "HTTPDigestAuthHandler", 
    "HTTPError", 
    "HTTPErrorProcessor", 
    "HTTPHandler", 
    "HTTPPasswordMgr", 
    "HTTPPasswordMgrWithDefaultRealm", 
    "HTTPRedirectHandler", 
    "HTTPSHandler", 
    "OpenerDirector", 
    "ProxyBasicAuthHandler", 
    "ProxyDigestAuthHandler", 
    "ProxyHandler", 
    "Request", 
    "StringIO", 
    "URLError", 
    "UnknownHandler", 
    "_cut_port_re", 
    "_have_ssl", 
    "_opener", 
    "_parse_proxy", 
    "_safe_gethostbyname", 
    "addinfourl", 
    "base64", 
    "bisect", 
    "build_opener", 
    "ftpwrapper", 
    "getproxies", 
    "hashlib", 
    "httplib", 
    "install_opener", 
    "localhost", 
    "mimetools", 
    "os", 
    "parse_http_list", 
    "parse_keqv_list", 
    "posixpath", 
    "proxy_bypass", 
    "quote", 
    "random", 
    "randombytes", 
    "re", 
    "request_host", 
    "socket", 
    "splitattr", 
    "splithost", 
    "splitpasswd", 
    "splitport", 
    "splittag", 
    "splittype", 
    "splituser", 
    "splitvalue", 
    "ssl", 
    "sys", 
    "time", 
    "toBytes", 
    "unquote", 
    "unwrap", 
    "url2pathname", 
    "urlopen", 
    "urlparse", 
    "warnings"
  ]
}

### urllib2.AbstractBasicAuthHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "http_error_auth_reqed", 
    "retry_http_basic_auth", 
    "rx"
  ], 
  "bases": []
}

### urllib2.AbstractBasicAuthHandler.http_error_auth_reqed

- Kind: method
- Signature: (self, authreq, host, req, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.AbstractBasicAuthHandler", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "authreq", 
      "host", 
      "req", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.AbstractBasicAuthHandler.retry_http_basic_auth

- Kind: method
- Signature: (self, host, req, realm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.AbstractBasicAuthHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "host", 
      "req", 
      "realm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.AbstractDigestAuthHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "get_algorithm_impls", 
    "get_authorization", 
    "get_cnonce", 
    "get_entity_digest", 
    "http_error_auth_reqed", 
    "reset_retry_count", 
    "retry_http_digest_auth"
  ], 
  "bases": []
}

### urllib2.AbstractDigestAuthHandler.get_algorithm_impls

- Kind: method
- Signature: (self, algorithm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.AbstractDigestAuthHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "algorithm"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.AbstractDigestAuthHandler.get_authorization

- Kind: method
- Signature: (self, req, chal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.AbstractDigestAuthHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "req", 
      "chal"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.AbstractDigestAuthHandler.get_cnonce

- Kind: method
- Signature: (self, nonce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.AbstractDigestAuthHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nonce"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.AbstractDigestAuthHandler.get_entity_digest

- Kind: method
- Signature: (self, data, chal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.AbstractDigestAuthHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "chal"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1080, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.AbstractDigestAuthHandler.http_error_auth_reqed

- Kind: method
- Signature: (self, auth_header, host, req, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.AbstractDigestAuthHandler", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "auth_header", 
      "host", 
      "req", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.AbstractDigestAuthHandler.reset_retry_count

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.AbstractDigestAuthHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.AbstractDigestAuthHandler.retry_http_digest_auth

- Kind: method
- Signature: (self, req, auth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.AbstractDigestAuthHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "req", 
      "auth"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.AbstractHTTPHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "do_open", 
    "do_request_", 
    "set_http_debuglevel"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### urllib2.AbstractHTTPHandler.do_open

- Kind: method
- Signature: (self, http_class, req, **http_conn_args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.AbstractHTTPHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "http_class", 
      "req"
    ], 
    "code_flags": 16411, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### urllib2.AbstractHTTPHandler.do_request_

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.AbstractHTTPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "request"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.AbstractHTTPHandler.set_http_debuglevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.AbstractHTTPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.BaseHandler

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

### urllib2.BaseHandler.add_parent

- Kind: method
- Signature: (self_, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.BaseHandler", 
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

### urllib2.BaseHandler.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.BaseHandler", 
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

### urllib2.CacheFTPHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "check_cache", 
    "clear_cache", 
    "connect_ftp", 
    "setMaxConns", 
    "setTimeout"
  ], 
  "bases": [
    "urllib2.FTPHandler"
  ]
}

### urllib2.CacheFTPHandler.check_cache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.CacheFTPHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.CacheFTPHandler.clear_cache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.CacheFTPHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.CacheFTPHandler.connect_ftp

- Kind: method
- Signature: (self, user, passwd, host, port, dirs, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.CacheFTPHandler", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "user", 
      "passwd", 
      "host", 
      "port", 
      "dirs", 
      "timeout"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.CacheFTPHandler.setMaxConns

- Kind: method
- Signature: (self, m)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.CacheFTPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "m"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.CacheFTPHandler.setTimeout

- Kind: method
- Signature: (self, t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.CacheFTPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "t"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.FTPHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "connect_ftp", 
    "ftp_open"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### urllib2.FTPHandler.connect_ftp

- Kind: method
- Signature: (self, user, passwd, host, port, dirs, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.FTPHandler", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "user", 
      "passwd", 
      "host", 
      "port", 
      "dirs", 
      "timeout"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.FTPHandler.ftp_open

- Kind: method
- Signature: (self, req)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.FTPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "req"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.FileHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "file_open", 
    "get_names", 
    "names", 
    "open_local_file"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### urllib2.FileHandler.file_open

- Kind: method
- Signature: (self, req)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.FileHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "req"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.FileHandler.get_names

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.FileHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.FileHandler.open_local_file

- Kind: method
- Signature: (self, req)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.FileHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "req"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPBasicAuthHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "auth_header", 
    "http_error_401"
  ], 
  "bases": [
    "urllib2.AbstractBasicAuthHandler", 
    "urllib2.BaseHandler"
  ]
}

### urllib2.HTTPBasicAuthHandler.http_error_401

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPBasicAuthHandler", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "req", 
      "fp", 
      "code", 
      "msg", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPCookieProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "http_request", 
    "http_response", 
    "https_request", 
    "https_response"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### urllib2.HTTPCookieProcessor.http_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPCookieProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "request"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPCookieProcessor.http_response

- Kind: method
- Signature: (self, request, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPCookieProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "request", 
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPCookieProcessor.https_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPCookieProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "request"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPCookieProcessor.https_response

- Kind: method
- Signature: (self, request, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPCookieProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "request", 
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPDefaultErrorHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "http_error_default"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### urllib2.HTTPDefaultErrorHandler.http_error_default

- Kind: method
- Signature: (self, req, fp, code, msg, hdrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPDefaultErrorHandler", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "req", 
      "fp", 
      "code", 
      "msg", 
      "hdrs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPDigestAuthHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "auth_header", 
    "handler_order", 
    "http_error_401"
  ], 
  "bases": [
    "urllib2.BaseHandler", 
    "urllib2.AbstractDigestAuthHandler"
  ]
}

### urllib2.HTTPDigestAuthHandler.http_error_401

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPDigestAuthHandler", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "req", 
      "fp", 
      "code", 
      "msg", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPError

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

### urllib2.HTTPError._HTTPError__super_init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPError", 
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

### urllib2.HTTPError.info

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPError", 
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

### urllib2.HTTPError.reason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "urllib2.HTTPError"
}

### urllib2.HTTPErrorProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "handler_order", 
    "http_response", 
    "https_response"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### urllib2.HTTPErrorProcessor.http_response

- Kind: method
- Signature: (self, request, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPErrorProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "request", 
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPErrorProcessor.https_response

- Kind: method
- Signature: (self, request, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPErrorProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "request", 
      "response"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "http_open", 
    "http_request"
  ], 
  "bases": [
    "urllib2.AbstractHTTPHandler"
  ]
}

### urllib2.HTTPHandler.http_open

- Kind: method
- Signature: (self, req)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "req"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPHandler.http_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "request"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPPasswordMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "add_password", 
    "find_user_password", 
    "is_suburi", 
    "reduce_uri"
  ], 
  "bases": []
}

### urllib2.HTTPPasswordMgr.add_password

- Kind: method
- Signature: (self, realm, uri, user, passwd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPPasswordMgr", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "realm", 
      "uri", 
      "user", 
      "passwd"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPPasswordMgr.find_user_password

- Kind: method
- Signature: (self, realm, authuri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPPasswordMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "realm", 
      "authuri"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPPasswordMgr.is_suburi

- Kind: method
- Signature: (self, base, test)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPPasswordMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "base", 
      "test"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPPasswordMgr.reduce_uri

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPPasswordMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uri", 
      "default_port"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPPasswordMgrWithDefaultRealm

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "find_user_password"
  ], 
  "bases": [
    "urllib2.HTTPPasswordMgr"
  ]
}

### urllib2.HTTPPasswordMgrWithDefaultRealm.find_user_password

- Kind: method
- Signature: (self, realm, authuri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPPasswordMgrWithDefaultRealm", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "realm", 
      "authuri"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 844, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPRedirectHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "http_error_301", 
    "http_error_302", 
    "http_error_303", 
    "http_error_307", 
    "inf_msg", 
    "max_redirections", 
    "max_repeats", 
    "redirect_request"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### urllib2.HTTPRedirectHandler.http_error_301

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPRedirectHandler", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "req", 
      "fp", 
      "code", 
      "msg", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPRedirectHandler.http_error_302

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPRedirectHandler", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "req", 
      "fp", 
      "code", 
      "msg", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPRedirectHandler.http_error_303

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPRedirectHandler", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "req", 
      "fp", 
      "code", 
      "msg", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPRedirectHandler.http_error_307

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPRedirectHandler", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "req", 
      "fp", 
      "code", 
      "msg", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPRedirectHandler.redirect_request

- Kind: method
- Signature: (self, req, fp, code, msg, headers, newurl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPRedirectHandler", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "req", 
      "fp", 
      "code", 
      "msg", 
      "headers", 
      "newurl"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 566, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPSHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "https_open", 
    "https_request"
  ], 
  "bases": [
    "urllib2.AbstractHTTPHandler"
  ]
}

### urllib2.HTTPSHandler.https_open

- Kind: method
- Signature: (self, req)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPSHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "req"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.HTTPSHandler.https_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.HTTPSHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "request"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.OpenerDirector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_call_chain", 
    "_open", 
    "add_handler", 
    "close", 
    "error", 
    "open"
  ], 
  "bases": []
}

### urllib2.OpenerDirector._call_chain

- Kind: method
- Signature: (self, chain, kind, meth_name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.OpenerDirector", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chain", 
      "kind", 
      "meth_name"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### urllib2.OpenerDirector._open

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.OpenerDirector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "req", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.OpenerDirector.add_handler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.OpenerDirector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.OpenerDirector.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.OpenerDirector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.OpenerDirector.error

- Kind: method
- Signature: (self, proto, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.OpenerDirector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proto"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### urllib2.OpenerDirector.open

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.OpenerDirector", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fullurl", 
      "data", 
      "timeout"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.ProxyBasicAuthHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "auth_header", 
    "http_error_407"
  ], 
  "bases": [
    "urllib2.AbstractBasicAuthHandler", 
    "urllib2.BaseHandler"
  ]
}

### urllib2.ProxyBasicAuthHandler.http_error_407

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.ProxyBasicAuthHandler", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "req", 
      "fp", 
      "code", 
      "msg", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.ProxyDigestAuthHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "auth_header", 
    "handler_order", 
    "http_error_407"
  ], 
  "bases": [
    "urllib2.BaseHandler", 
    "urllib2.AbstractDigestAuthHandler"
  ]
}

### urllib2.ProxyDigestAuthHandler.http_error_407

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.ProxyDigestAuthHandler", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "req", 
      "fp", 
      "code", 
      "msg", 
      "headers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.ProxyHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "handler_order", 
    "proxy_open"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### urllib2.ProxyHandler.proxy_open

- Kind: method
- Signature: (self, req, proxy, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.ProxyHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "req", 
      "proxy", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.Request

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

### urllib2.Request.add_data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.add_header

- Kind: method
- Signature: (self, key, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.add_unredirected_header

- Kind: method
- Signature: (self, key, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.get_data

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.get_full_url

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.get_header

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.get_host

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.get_method

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.get_origin_req_host

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.get_selector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.get_type

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.has_data

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.has_header

- Kind: method
- Signature: (self, header_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.has_proxy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.header_items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.is_unverifiable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.Request.set_proxy

- Kind: method
- Signature: (self, host, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.Request", 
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

### urllib2.StringIO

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

### urllib2.URLError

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

### urllib2.UnknownHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "unknown_open"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### urllib2.UnknownHandler.unknown_open

- Kind: method
- Signature: (self, req)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.UnknownHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "req"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2._have_ssl

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### urllib2._parse_proxy

- Kind: function
- Signature: (proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "proxy"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2._safe_gethostbyname

- Kind: function
- Signature: (host)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "host"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.addinfourl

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

### urllib2.addinfourl.getcode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.addinfourl", 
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

### urllib2.addinfourl.geturl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.addinfourl", 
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

### urllib2.addinfourl.info

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.addinfourl", 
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

### urllib2.build_opener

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

### urllib2.ftpwrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "close", 
    "endtransfer", 
    "file_close", 
    "init", 
    "real_close", 
    "retrfile"
  ], 
  "bases": []
}

### urllib2.ftpwrapper.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.ftpwrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.ftpwrapper.endtransfer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.ftpwrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 936, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.ftpwrapper.file_close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.ftpwrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.ftpwrapper.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.ftpwrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.ftpwrapper.real_close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.ftpwrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 956, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.ftpwrapper.retrfile

- Kind: method
- Signature: (self, file, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "urllib2.ftpwrapper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "file", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.getproxies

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
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.install_opener

- Kind: function
- Signature: (opener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "opener"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.localhost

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
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.parse_http_list

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.parse_keqv_list

- Kind: function
- Signature: (l)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "l"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 1268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.proxy_bypass

- Kind: function
- Signature: (host)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "host"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.quote

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "safe"
    ], 
    "code_flags": 67, 
    "defaults": [
      "/"
    ], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.randombytes

- Kind: function
- Signature: (n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "n"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 928, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.request_host

- Kind: function
- Signature: (request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "request"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.splitattr

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "url"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.splithost

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "url"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.splitpasswd

- Kind: function
- Signature: (user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "user"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.splitport

- Kind: function
- Signature: (host)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "host"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.splittag

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "url"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.splittype

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "url"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1086, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.splituser

- Kind: function
- Signature: (host)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "host"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.splitvalue

- Kind: function
- Signature: (attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "attr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.toBytes

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "url"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.unquote

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.unwrap

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "url"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urllib.py", 
    "first_line": 1077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.url2pathname

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "url"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/nturl2path.py", 
    "first_line": 3, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### urllib2.urlopen

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "url", 
      "data", 
      "timeout", 
      "cafile", 
      "capath", 
      "cadefault", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.object>", 
      "", 
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/common/Lib/urllib2.py", 
    "first_line": 131, 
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

- urllib2.AbstractBasicAuthHandler — DECLARES_METHOD → urllib2.AbstractBasicAuthHandler.http_error_auth_reqed (Runtime class dictionary)
- urllib2.AbstractBasicAuthHandler — DECLARES_METHOD → urllib2.AbstractBasicAuthHandler.retry_http_basic_auth (Runtime class dictionary)
- urllib2.AbstractDigestAuthHandler — DECLARES_METHOD → urllib2.AbstractDigestAuthHandler.get_algorithm_impls (Runtime class dictionary)
- urllib2.AbstractDigestAuthHandler — DECLARES_METHOD → urllib2.AbstractDigestAuthHandler.get_authorization (Runtime class dictionary)
- urllib2.AbstractDigestAuthHandler — DECLARES_METHOD → urllib2.AbstractDigestAuthHandler.get_cnonce (Runtime class dictionary)
- urllib2.AbstractDigestAuthHandler — DECLARES_METHOD → urllib2.AbstractDigestAuthHandler.get_entity_digest (Runtime class dictionary)
- urllib2.AbstractDigestAuthHandler — DECLARES_METHOD → urllib2.AbstractDigestAuthHandler.http_error_auth_reqed (Runtime class dictionary)
- urllib2.AbstractDigestAuthHandler — DECLARES_METHOD → urllib2.AbstractDigestAuthHandler.reset_retry_count (Runtime class dictionary)
- urllib2.AbstractDigestAuthHandler — DECLARES_METHOD → urllib2.AbstractDigestAuthHandler.retry_http_digest_auth (Runtime class dictionary)
- urllib2.AbstractHTTPHandler — DECLARES_METHOD → urllib2.AbstractHTTPHandler.do_open (Runtime class dictionary)
- urllib2.AbstractHTTPHandler — DECLARES_METHOD → urllib2.AbstractHTTPHandler.do_request_ (Runtime class dictionary)
- urllib2.AbstractHTTPHandler — DECLARES_METHOD → urllib2.AbstractHTTPHandler.set_http_debuglevel (Runtime class dictionary)
- urllib2.AbstractHTTPHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- urllib2.BaseHandler — DECLARES_METHOD → urllib2.BaseHandler.add_parent (Runtime class dictionary)
- urllib2.BaseHandler — DECLARES_METHOD → urllib2.BaseHandler.close (Runtime class dictionary)
- urllib2.CacheFTPHandler — DECLARES_METHOD → urllib2.CacheFTPHandler.check_cache (Runtime class dictionary)
- urllib2.CacheFTPHandler — DECLARES_METHOD → urllib2.CacheFTPHandler.clear_cache (Runtime class dictionary)
- urllib2.CacheFTPHandler — DECLARES_METHOD → urllib2.CacheFTPHandler.connect_ftp (Runtime class dictionary)
- urllib2.CacheFTPHandler — DECLARES_METHOD → urllib2.CacheFTPHandler.setMaxConns (Runtime class dictionary)
- urllib2.CacheFTPHandler — DECLARES_METHOD → urllib2.CacheFTPHandler.setTimeout (Runtime class dictionary)
- urllib2.CacheFTPHandler — INHERITS → urllib2.FTPHandler (Runtime class __bases__)
- urllib2.FTPHandler — DECLARES_METHOD → urllib2.FTPHandler.connect_ftp (Runtime class dictionary)
- urllib2.FTPHandler — DECLARES_METHOD → urllib2.FTPHandler.ftp_open (Runtime class dictionary)
- urllib2.FTPHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- urllib2.FileHandler — DECLARES_METHOD → urllib2.FileHandler.file_open (Runtime class dictionary)
- urllib2.FileHandler — DECLARES_METHOD → urllib2.FileHandler.get_names (Runtime class dictionary)
- urllib2.FileHandler — DECLARES_METHOD → urllib2.FileHandler.open_local_file (Runtime class dictionary)
- urllib2.FileHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- urllib2.HTTPBasicAuthHandler — DECLARES_METHOD → urllib2.HTTPBasicAuthHandler.http_error_401 (Runtime class dictionary)
- urllib2.HTTPBasicAuthHandler — INHERITS → urllib2.AbstractBasicAuthHandler (Runtime class __bases__)
- urllib2.HTTPBasicAuthHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- urllib2.HTTPCookieProcessor — DECLARES_METHOD → urllib2.HTTPCookieProcessor.http_request (Runtime class dictionary)
- urllib2.HTTPCookieProcessor — DECLARES_METHOD → urllib2.HTTPCookieProcessor.http_response (Runtime class dictionary)
- urllib2.HTTPCookieProcessor — DECLARES_METHOD → urllib2.HTTPCookieProcessor.https_request (Runtime class dictionary)
- urllib2.HTTPCookieProcessor — DECLARES_METHOD → urllib2.HTTPCookieProcessor.https_response (Runtime class dictionary)
- urllib2.HTTPCookieProcessor — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- urllib2.HTTPDefaultErrorHandler — DECLARES_METHOD → urllib2.HTTPDefaultErrorHandler.http_error_default (Runtime class dictionary)
- urllib2.HTTPDefaultErrorHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- urllib2.HTTPDigestAuthHandler — DECLARES_METHOD → urllib2.HTTPDigestAuthHandler.http_error_401 (Runtime class dictionary)
- urllib2.HTTPDigestAuthHandler — INHERITS → urllib2.AbstractDigestAuthHandler (Runtime class __bases__)
- urllib2.HTTPDigestAuthHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- urllib2.HTTPErrorProcessor — DECLARES_METHOD → urllib2.HTTPErrorProcessor.http_response (Runtime class dictionary)
- urllib2.HTTPErrorProcessor — DECLARES_METHOD → urllib2.HTTPErrorProcessor.https_response (Runtime class dictionary)
- urllib2.HTTPErrorProcessor — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- urllib2.HTTPError — DECLARES_METHOD → urllib2.HTTPError._HTTPError__super_init (Runtime class dictionary)
- urllib2.HTTPError — DECLARES_METHOD → urllib2.HTTPError.info (Runtime class dictionary)
- urllib2.HTTPError — DECLARES_PROPERTY → urllib2.HTTPError.reason (Runtime property descriptor)
- urllib2.HTTPError — INHERITS → urllib.addinfourl (Runtime class __bases__)
- urllib2.HTTPError — INHERITS → urllib2.URLError (Runtime class __bases__)
- urllib2.HTTPHandler — DECLARES_METHOD → urllib2.HTTPHandler.http_open (Runtime class dictionary)
- urllib2.HTTPHandler — DECLARES_METHOD → urllib2.HTTPHandler.http_request (Runtime class dictionary)
- urllib2.HTTPHandler — INHERITS → urllib2.AbstractHTTPHandler (Runtime class __bases__)
- urllib2.HTTPPasswordMgrWithDefaultRealm — DECLARES_METHOD → urllib2.HTTPPasswordMgrWithDefaultRealm.find_user_password (Runtime class dictionary)
- urllib2.HTTPPasswordMgrWithDefaultRealm — INHERITS → urllib2.HTTPPasswordMgr (Runtime class __bases__)
- urllib2.HTTPPasswordMgr — DECLARES_METHOD → urllib2.HTTPPasswordMgr.add_password (Runtime class dictionary)
- urllib2.HTTPPasswordMgr — DECLARES_METHOD → urllib2.HTTPPasswordMgr.find_user_password (Runtime class dictionary)
- urllib2.HTTPPasswordMgr — DECLARES_METHOD → urllib2.HTTPPasswordMgr.is_suburi (Runtime class dictionary)
- urllib2.HTTPPasswordMgr — DECLARES_METHOD → urllib2.HTTPPasswordMgr.reduce_uri (Runtime class dictionary)
- urllib2.HTTPRedirectHandler — DECLARES_METHOD → urllib2.HTTPRedirectHandler.http_error_301 (Runtime class dictionary)
- urllib2.HTTPRedirectHandler — DECLARES_METHOD → urllib2.HTTPRedirectHandler.http_error_302 (Runtime class dictionary)
- urllib2.HTTPRedirectHandler — DECLARES_METHOD → urllib2.HTTPRedirectHandler.http_error_303 (Runtime class dictionary)
- urllib2.HTTPRedirectHandler — DECLARES_METHOD → urllib2.HTTPRedirectHandler.http_error_307 (Runtime class dictionary)
- urllib2.HTTPRedirectHandler — DECLARES_METHOD → urllib2.HTTPRedirectHandler.redirect_request (Runtime class dictionary)
- urllib2.HTTPRedirectHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- urllib2.HTTPSHandler — DECLARES_METHOD → urllib2.HTTPSHandler.https_open (Runtime class dictionary)
- urllib2.HTTPSHandler — DECLARES_METHOD → urllib2.HTTPSHandler.https_request (Runtime class dictionary)
- urllib2.HTTPSHandler — INHERITS → urllib2.AbstractHTTPHandler (Runtime class __bases__)
- urllib2.OpenerDirector — DECLARES_METHOD → urllib2.OpenerDirector._call_chain (Runtime class dictionary)
- urllib2.OpenerDirector — DECLARES_METHOD → urllib2.OpenerDirector._open (Runtime class dictionary)
- urllib2.OpenerDirector — DECLARES_METHOD → urllib2.OpenerDirector.add_handler (Runtime class dictionary)
- urllib2.OpenerDirector — DECLARES_METHOD → urllib2.OpenerDirector.close (Runtime class dictionary)
- urllib2.OpenerDirector — DECLARES_METHOD → urllib2.OpenerDirector.error (Runtime class dictionary)
- urllib2.OpenerDirector — DECLARES_METHOD → urllib2.OpenerDirector.open (Runtime class dictionary)
- urllib2.ProxyBasicAuthHandler — DECLARES_METHOD → urllib2.ProxyBasicAuthHandler.http_error_407 (Runtime class dictionary)
- urllib2.ProxyBasicAuthHandler — INHERITS → urllib2.AbstractBasicAuthHandler (Runtime class __bases__)
- urllib2.ProxyBasicAuthHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- urllib2.ProxyDigestAuthHandler — DECLARES_METHOD → urllib2.ProxyDigestAuthHandler.http_error_407 (Runtime class dictionary)
- urllib2.ProxyDigestAuthHandler — INHERITS → urllib2.AbstractDigestAuthHandler (Runtime class __bases__)
- urllib2.ProxyDigestAuthHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- urllib2.ProxyHandler — DECLARES_METHOD → urllib2.ProxyHandler.proxy_open (Runtime class dictionary)
- urllib2.ProxyHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.add_data (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.add_header (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.add_unredirected_header (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.get_data (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.get_full_url (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.get_header (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.get_host (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.get_method (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.get_origin_req_host (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.get_selector (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.get_type (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.has_data (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.has_header (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.has_proxy (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.header_items (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.is_unverifiable (Runtime class dictionary)
- urllib2.Request — DECLARES_METHOD → urllib2.Request.set_proxy (Runtime class dictionary)
- urllib2.URLError — INHERITS → exceptions.IOError (Runtime class __bases__)
- urllib2.UnknownHandler — DECLARES_METHOD → urllib2.UnknownHandler.unknown_open (Runtime class dictionary)
- urllib2.UnknownHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- urllib2.addinfourl — DECLARES_METHOD → urllib2.addinfourl.getcode (Runtime class dictionary)
- urllib2.addinfourl — DECLARES_METHOD → urllib2.addinfourl.geturl (Runtime class dictionary)
- urllib2.addinfourl — DECLARES_METHOD → urllib2.addinfourl.info (Runtime class dictionary)
- urllib2.addinfourl — INHERITS → urllib.addbase (Runtime class __bases__)
- urllib2.ftpwrapper — DECLARES_METHOD → urllib2.ftpwrapper.close (Runtime class dictionary)
- urllib2.ftpwrapper — DECLARES_METHOD → urllib2.ftpwrapper.endtransfer (Runtime class dictionary)
- urllib2.ftpwrapper — DECLARES_METHOD → urllib2.ftpwrapper.file_close (Runtime class dictionary)
- urllib2.ftpwrapper — DECLARES_METHOD → urllib2.ftpwrapper.init (Runtime class dictionary)
- urllib2.ftpwrapper — DECLARES_METHOD → urllib2.ftpwrapper.real_close (Runtime class dictionary)
- urllib2.ftpwrapper — DECLARES_METHOD → urllib2.ftpwrapper.retrfile (Runtime class dictionary)
- urllib2 — IMPORTS → base64 (Runtime module namespace reference)
- urllib2 — IMPORTS → bisect (Runtime module namespace reference)
- urllib2 — IMPORTS → hashlib (Runtime module namespace reference)
- urllib2 — IMPORTS → httplib (Runtime module namespace reference)
- urllib2 — IMPORTS → mimetools (Runtime module namespace reference)
- urllib2 — IMPORTS → os (Runtime module namespace reference)
- urllib2 — IMPORTS → posixpath (Runtime module namespace reference)
- urllib2 — IMPORTS → random (Runtime module namespace reference)
- urllib2 — IMPORTS → re (Runtime module namespace reference)
- urllib2 — IMPORTS → socket (Runtime module namespace reference)
- urllib2 — IMPORTS → ssl (Runtime module namespace reference)
- urllib2 — IMPORTS → sys (Runtime module namespace reference)
- urllib2 — IMPORTS → time (Runtime module namespace reference)
- urllib2 — IMPORTS → urlparse (Runtime module namespace reference)
- urllib2 — IMPORTS → warnings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:08Z | runtime_introspection | Read-only REPL inventory: 141 symbols and 126 relationships.
