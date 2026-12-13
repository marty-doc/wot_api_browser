# future.moves.urllib.request runtime API

- Module: future.moves.urllib.request
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:20Z
- Symbols: 191
- Resources: 0

## Runtime symbols

### future.moves.urllib.request

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 97, 
  "attribute_names": [
    "AbstractBasicAuthHandler", 
    "AbstractDigestAuthHandler", 
    "AbstractHTTPHandler", 
    "BaseHandler", 
    "CacheFTPHandler", 
    "FTPHandler", 
    "FancyURLopener", 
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
    "PY3", 
    "ProxyBasicAuthHandler", 
    "ProxyDigestAuthHandler", 
    "ProxyHandler", 
    "Request", 
    "StringIO", 
    "URLError", 
    "URLopener", 
    "UnknownHandler", 
    "absolute_import", 
    "addinfourl", 
    "base64", 
    "basejoin", 
    "bisect", 
    "build_opener", 
    "ftperrors", 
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
    "parse_qs", 
    "parse_qsl", 
    "pathname2url", 
    "posixpath", 
    "proxy_bypass", 
    "quote", 
    "quote_plus", 
    "random", 
    "randombytes", 
    "re", 
    "request_host", 
    "socket", 
    "splitattr", 
    "splithost", 
    "splitnport", 
    "splitpasswd", 
    "splitport", 
    "splitquery", 
    "splittag", 
    "splittype", 
    "splituser", 
    "splitvalue", 
    "ssl", 
    "suspend_hooks", 
    "sys", 
    "thishost", 
    "time", 
    "toBytes", 
    "to_bytes", 
    "unquote", 
    "unquote_plus", 
    "unwrap", 
    "url2pathname", 
    "urlcleanup", 
    "urldefrag", 
    "urlencode", 
    "urljoin", 
    "urlopen", 
    "urlparse", 
    "urlretrieve", 
    "urlsplit", 
    "urlunparse", 
    "urlunsplit", 
    "warnings"
  ]
}

### future.moves.urllib.request.AbstractBasicAuthHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "http_error_auth_reqed", 
    "retry_http_basic_auth", 
    "rx"
  ], 
  "bases": []
}

### future.moves.urllib.request.AbstractBasicAuthHandler.http_error_auth_reqed

- Kind: method
- Signature: (self, authreq, host, req, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.AbstractBasicAuthHandler"
}

### future.moves.urllib.request.AbstractBasicAuthHandler.retry_http_basic_auth

- Kind: method
- Signature: (self, host, req, realm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.AbstractBasicAuthHandler"
}

### future.moves.urllib.request.AbstractDigestAuthHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### future.moves.urllib.request.AbstractDigestAuthHandler.get_algorithm_impls

- Kind: method
- Signature: (self, algorithm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.AbstractDigestAuthHandler"
}

### future.moves.urllib.request.AbstractDigestAuthHandler.get_authorization

- Kind: method
- Signature: (self, req, chal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.AbstractDigestAuthHandler"
}

### future.moves.urllib.request.AbstractDigestAuthHandler.get_cnonce

- Kind: method
- Signature: (self, nonce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.AbstractDigestAuthHandler"
}

### future.moves.urllib.request.AbstractDigestAuthHandler.get_entity_digest

- Kind: method
- Signature: (self, data, chal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.AbstractDigestAuthHandler"
}

### future.moves.urllib.request.AbstractDigestAuthHandler.http_error_auth_reqed

- Kind: method
- Signature: (self, auth_header, host, req, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.AbstractDigestAuthHandler"
}

### future.moves.urllib.request.AbstractDigestAuthHandler.reset_retry_count

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.AbstractDigestAuthHandler"
}

### future.moves.urllib.request.AbstractDigestAuthHandler.retry_http_digest_auth

- Kind: method
- Signature: (self, req, auth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.AbstractDigestAuthHandler"
}

### future.moves.urllib.request.AbstractHTTPHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "do_open", 
    "do_request_", 
    "set_http_debuglevel"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### future.moves.urllib.request.AbstractHTTPHandler.do_open

- Kind: method
- Signature: (self, http_class, req, **http_conn_args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.AbstractHTTPHandler"
}

### future.moves.urllib.request.AbstractHTTPHandler.do_request_

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.AbstractHTTPHandler"
}

### future.moves.urllib.request.AbstractHTTPHandler.set_http_debuglevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.AbstractHTTPHandler"
}

### future.moves.urllib.request.BaseHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "add_parent", 
    "close", 
    "handler_order"
  ], 
  "bases": []
}

### future.moves.urllib.request.BaseHandler.add_parent

- Kind: method
- Signature: (self_, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.BaseHandler"
}

### future.moves.urllib.request.BaseHandler.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.BaseHandler"
}

### future.moves.urllib.request.CacheFTPHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### future.moves.urllib.request.CacheFTPHandler.check_cache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.CacheFTPHandler"
}

### future.moves.urllib.request.CacheFTPHandler.clear_cache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.CacheFTPHandler"
}

### future.moves.urllib.request.CacheFTPHandler.connect_ftp

- Kind: method
- Signature: (self, user, passwd, host, port, dirs, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.CacheFTPHandler"
}

### future.moves.urllib.request.CacheFTPHandler.setMaxConns

- Kind: method
- Signature: (self, m)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.CacheFTPHandler"
}

### future.moves.urllib.request.CacheFTPHandler.setTimeout

- Kind: method
- Signature: (self, t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.CacheFTPHandler"
}

### future.moves.urllib.request.FTPHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "connect_ftp", 
    "ftp_open"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### future.moves.urllib.request.FTPHandler.connect_ftp

- Kind: method
- Signature: (self, user, passwd, host, port, dirs, timeout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FTPHandler"
}

### future.moves.urllib.request.FTPHandler.ftp_open

- Kind: method
- Signature: (self, req)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FTPHandler"
}

### future.moves.urllib.request.FancyURLopener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "get_user_passwd", 
    "http_error_301", 
    "http_error_302", 
    "http_error_303", 
    "http_error_307", 
    "http_error_401", 
    "http_error_407", 
    "http_error_default", 
    "prompt_user_passwd", 
    "redirect_internal", 
    "retry_http_basic_auth", 
    "retry_https_basic_auth", 
    "retry_proxy_http_basic_auth", 
    "retry_proxy_https_basic_auth"
  ], 
  "bases": [
    "urllib.URLopener"
  ]
}

### future.moves.urllib.request.FancyURLopener.get_user_passwd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

### future.moves.urllib.request.FancyURLopener.http_error_301

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

### future.moves.urllib.request.FancyURLopener.http_error_302

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

### future.moves.urllib.request.FancyURLopener.http_error_303

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

### future.moves.urllib.request.FancyURLopener.http_error_307

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

### future.moves.urllib.request.FancyURLopener.http_error_401

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

### future.moves.urllib.request.FancyURLopener.http_error_407

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

### future.moves.urllib.request.FancyURLopener.http_error_default

- Kind: method
- Signature: (self, url, fp, errcode, errmsg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

### future.moves.urllib.request.FancyURLopener.prompt_user_passwd

- Kind: method
- Signature: (self, host, realm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

### future.moves.urllib.request.FancyURLopener.redirect_internal

- Kind: method
- Signature: (self, url, fp, errcode, errmsg, headers, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

### future.moves.urllib.request.FancyURLopener.retry_http_basic_auth

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

### future.moves.urllib.request.FancyURLopener.retry_https_basic_auth

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

### future.moves.urllib.request.FancyURLopener.retry_proxy_http_basic_auth

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

### future.moves.urllib.request.FancyURLopener.retry_proxy_https_basic_auth

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FancyURLopener"
}

### future.moves.urllib.request.FileHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### future.moves.urllib.request.FileHandler.file_open

- Kind: method
- Signature: (self, req)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FileHandler"
}

### future.moves.urllib.request.FileHandler.get_names

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FileHandler"
}

### future.moves.urllib.request.FileHandler.open_local_file

- Kind: method
- Signature: (self, req)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.FileHandler"
}

### future.moves.urllib.request.HTTPBasicAuthHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "auth_header", 
    "http_error_401"
  ], 
  "bases": [
    "urllib2.AbstractBasicAuthHandler", 
    "urllib2.BaseHandler"
  ]
}

### future.moves.urllib.request.HTTPBasicAuthHandler.http_error_401

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPBasicAuthHandler"
}

### future.moves.urllib.request.HTTPCookieProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### future.moves.urllib.request.HTTPCookieProcessor.http_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPCookieProcessor"
}

### future.moves.urllib.request.HTTPCookieProcessor.http_response

- Kind: method
- Signature: (self, request, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPCookieProcessor"
}

### future.moves.urllib.request.HTTPCookieProcessor.https_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPCookieProcessor"
}

### future.moves.urllib.request.HTTPCookieProcessor.https_response

- Kind: method
- Signature: (self, request, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPCookieProcessor"
}

### future.moves.urllib.request.HTTPDefaultErrorHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "http_error_default"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### future.moves.urllib.request.HTTPDefaultErrorHandler.http_error_default

- Kind: method
- Signature: (self, req, fp, code, msg, hdrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPDefaultErrorHandler"
}

### future.moves.urllib.request.HTTPDigestAuthHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### future.moves.urllib.request.HTTPDigestAuthHandler.http_error_401

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPDigestAuthHandler"
}

### future.moves.urllib.request.HTTPError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### future.moves.urllib.request.HTTPError._HTTPError__super_init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPError"
}

### future.moves.urllib.request.HTTPError.info

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPError"
}

### future.moves.urllib.request.HTTPError.reason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "future.moves.urllib.request.HTTPError"
}

### future.moves.urllib.request.HTTPErrorProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "handler_order", 
    "http_response", 
    "https_response"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### future.moves.urllib.request.HTTPErrorProcessor.http_response

- Kind: method
- Signature: (self, request, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPErrorProcessor"
}

### future.moves.urllib.request.HTTPErrorProcessor.https_response

- Kind: method
- Signature: (self, request, response)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPErrorProcessor"
}

### future.moves.urllib.request.HTTPHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "http_open", 
    "http_request"
  ], 
  "bases": [
    "urllib2.AbstractHTTPHandler"
  ]
}

### future.moves.urllib.request.HTTPHandler.http_open

- Kind: method
- Signature: (self, req)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPHandler"
}

### future.moves.urllib.request.HTTPHandler.http_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPHandler"
}

### future.moves.urllib.request.HTTPPasswordMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "add_password", 
    "find_user_password", 
    "is_suburi", 
    "reduce_uri"
  ], 
  "bases": []
}

### future.moves.urllib.request.HTTPPasswordMgr.add_password

- Kind: method
- Signature: (self, realm, uri, user, passwd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPPasswordMgr"
}

### future.moves.urllib.request.HTTPPasswordMgr.find_user_password

- Kind: method
- Signature: (self, realm, authuri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPPasswordMgr"
}

### future.moves.urllib.request.HTTPPasswordMgr.is_suburi

- Kind: method
- Signature: (self, base, test)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPPasswordMgr"
}

### future.moves.urllib.request.HTTPPasswordMgr.reduce_uri

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPPasswordMgr"
}

### future.moves.urllib.request.HTTPPasswordMgrWithDefaultRealm

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "find_user_password"
  ], 
  "bases": [
    "urllib2.HTTPPasswordMgr"
  ]
}

### future.moves.urllib.request.HTTPPasswordMgrWithDefaultRealm.find_user_password

- Kind: method
- Signature: (self, realm, authuri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPPasswordMgrWithDefaultRealm"
}

### future.moves.urllib.request.HTTPRedirectHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### future.moves.urllib.request.HTTPRedirectHandler.http_error_301

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPRedirectHandler"
}

### future.moves.urllib.request.HTTPRedirectHandler.http_error_302

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPRedirectHandler"
}

### future.moves.urllib.request.HTTPRedirectHandler.http_error_303

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPRedirectHandler"
}

### future.moves.urllib.request.HTTPRedirectHandler.http_error_307

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPRedirectHandler"
}

### future.moves.urllib.request.HTTPRedirectHandler.redirect_request

- Kind: method
- Signature: (self, req, fp, code, msg, headers, newurl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPRedirectHandler"
}

### future.moves.urllib.request.HTTPSHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "https_open", 
    "https_request"
  ], 
  "bases": [
    "urllib2.AbstractHTTPHandler"
  ]
}

### future.moves.urllib.request.HTTPSHandler.https_open

- Kind: method
- Signature: (self, req)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPSHandler"
}

### future.moves.urllib.request.HTTPSHandler.https_request

- Kind: method
- Signature: (self, request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.HTTPSHandler"
}

### future.moves.urllib.request.OpenerDirector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### future.moves.urllib.request.OpenerDirector._call_chain

- Kind: method
- Signature: (self, chain, kind, meth_name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.OpenerDirector"
}

### future.moves.urllib.request.OpenerDirector._open

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.OpenerDirector"
}

### future.moves.urllib.request.OpenerDirector.add_handler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.OpenerDirector"
}

### future.moves.urllib.request.OpenerDirector.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.OpenerDirector"
}

### future.moves.urllib.request.OpenerDirector.error

- Kind: method
- Signature: (self, proto, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.OpenerDirector"
}

### future.moves.urllib.request.OpenerDirector.open

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.OpenerDirector"
}

### future.moves.urllib.request.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### future.moves.urllib.request.ProxyBasicAuthHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "auth_header", 
    "http_error_407"
  ], 
  "bases": [
    "urllib2.AbstractBasicAuthHandler", 
    "urllib2.BaseHandler"
  ]
}

### future.moves.urllib.request.ProxyBasicAuthHandler.http_error_407

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.ProxyBasicAuthHandler"
}

### future.moves.urllib.request.ProxyDigestAuthHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### future.moves.urllib.request.ProxyDigestAuthHandler.http_error_407

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.ProxyDigestAuthHandler"
}

### future.moves.urllib.request.ProxyHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "handler_order", 
    "proxy_open"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### future.moves.urllib.request.ProxyHandler.proxy_open

- Kind: method
- Signature: (self, req, proxy, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.ProxyHandler"
}

### future.moves.urllib.request.Request

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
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

### future.moves.urllib.request.Request.add_data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.add_header

- Kind: method
- Signature: (self, key, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.add_unredirected_header

- Kind: method
- Signature: (self, key, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.get_data

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.get_full_url

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.get_header

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.get_host

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.get_method

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.get_origin_req_host

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.get_selector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.get_type

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.has_data

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.has_header

- Kind: method
- Signature: (self, header_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.has_proxy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.header_items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.is_unverifiable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.Request.set_proxy

- Kind: method
- Signature: (self, host, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.Request"
}

### future.moves.urllib.request.StringIO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

StringIO([s]) -- Return a StringIO-like stream for reading or writing

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.URLError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "exceptions.IOError"
  ]
}

### future.moves.urllib.request.URLopener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_URLopener__tempfiles", 
    "addheader", 
    "cleanup", 
    "close", 
    "http_error", 
    "http_error_default", 
    "open", 
    "open_data", 
    "open_file", 
    "open_ftp", 
    "open_http", 
    "open_https", 
    "open_local_file", 
    "open_unknown", 
    "open_unknown_proxy", 
    "retrieve", 
    "version"
  ], 
  "bases": []
}

### future.moves.urllib.request.URLopener.addheader

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.URLopener"
}

### future.moves.urllib.request.URLopener.cleanup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.URLopener"
}

### future.moves.urllib.request.URLopener.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.URLopener"
}

### future.moves.urllib.request.URLopener.http_error

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.URLopener"
}

### future.moves.urllib.request.URLopener.http_error_default

- Kind: method
- Signature: (self, url, fp, errcode, errmsg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.URLopener"
}

### future.moves.urllib.request.URLopener.open

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.URLopener"
}

### future.moves.urllib.request.URLopener.open_data

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.URLopener"
}

### future.moves.urllib.request.URLopener.open_file

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.URLopener"
}

### future.moves.urllib.request.URLopener.open_ftp

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.URLopener"
}

### future.moves.urllib.request.URLopener.open_http

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.URLopener"
}

### future.moves.urllib.request.URLopener.open_https

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.URLopener"
}

### future.moves.urllib.request.URLopener.open_local_file

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.URLopener"
}

### future.moves.urllib.request.URLopener.open_unknown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.URLopener"
}

### future.moves.urllib.request.URLopener.open_unknown_proxy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.URLopener"
}

### future.moves.urllib.request.URLopener.retrieve

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.URLopener"
}

### future.moves.urllib.request.UnknownHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "unknown_open"
  ], 
  "bases": [
    "urllib2.BaseHandler"
  ]
}

### future.moves.urllib.request.UnknownHandler.unknown_open

- Kind: method
- Signature: (self, req)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.UnknownHandler"
}

### future.moves.urllib.request.addinfourl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getcode", 
    "geturl", 
    "info"
  ], 
  "bases": [
    "urllib.addbase"
  ]
}

### future.moves.urllib.request.addinfourl.getcode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.addinfourl"
}

### future.moves.urllib.request.addinfourl.geturl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.addinfourl"
}

### future.moves.urllib.request.addinfourl.info

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.addinfourl"
}

### future.moves.urllib.request.basejoin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.build_opener

- Kind: function
- Signature: (*handlers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.ftperrors

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.ftpwrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### future.moves.urllib.request.ftpwrapper.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.ftpwrapper"
}

### future.moves.urllib.request.ftpwrapper.endtransfer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.ftpwrapper"
}

### future.moves.urllib.request.ftpwrapper.file_close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.ftpwrapper"
}

### future.moves.urllib.request.ftpwrapper.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.ftpwrapper"
}

### future.moves.urllib.request.ftpwrapper.real_close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.ftpwrapper"
}

### future.moves.urllib.request.ftpwrapper.retrfile

- Kind: method
- Signature: (self, file, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "future.moves.urllib.request.ftpwrapper"
}

### future.moves.urllib.request.getproxies

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.install_opener

- Kind: function
- Signature: (opener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.localhost

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.parse_http_list

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.parse_keqv_list

- Kind: function
- Signature: (l)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.parse_qs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.parse_qsl

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.pathname2url

- Kind: function
- Signature: (p)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.proxy_bypass

- Kind: function
- Signature: (host)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.quote

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.quote_plus

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.randombytes

- Kind: function
- Signature: (n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.request_host

- Kind: function
- Signature: (request)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.splitattr

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.splithost

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.splitnport

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.splitpasswd

- Kind: function
- Signature: (user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.splitport

- Kind: function
- Signature: (host)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.splitquery

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.splittag

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.splittype

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.splituser

- Kind: function
- Signature: (host)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.splitvalue

- Kind: function
- Signature: (attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.suspend_hooks

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### future.moves.urllib.request.thishost

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.toBytes

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.to_bytes

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.unquote

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.unquote_plus

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.unwrap

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.url2pathname

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.urlcleanup

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.urldefrag

- Kind: function
- Signature: (url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.urlencode

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.urljoin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.urlopen

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.urlparse

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.urlretrieve

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.urlsplit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.urlunparse

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### future.moves.urllib.request.urlunsplit

- Kind: function
- Signature: (data)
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

- future.moves.urllib.request.AbstractBasicAuthHandler — DECLARES_METHOD → future.moves.urllib.request.AbstractBasicAuthHandler.http_error_auth_reqed (Runtime class dictionary)
- future.moves.urllib.request.AbstractBasicAuthHandler — DECLARES_METHOD → future.moves.urllib.request.AbstractBasicAuthHandler.retry_http_basic_auth (Runtime class dictionary)
- future.moves.urllib.request.AbstractDigestAuthHandler — DECLARES_METHOD → future.moves.urllib.request.AbstractDigestAuthHandler.get_algorithm_impls (Runtime class dictionary)
- future.moves.urllib.request.AbstractDigestAuthHandler — DECLARES_METHOD → future.moves.urllib.request.AbstractDigestAuthHandler.get_authorization (Runtime class dictionary)
- future.moves.urllib.request.AbstractDigestAuthHandler — DECLARES_METHOD → future.moves.urllib.request.AbstractDigestAuthHandler.get_cnonce (Runtime class dictionary)
- future.moves.urllib.request.AbstractDigestAuthHandler — DECLARES_METHOD → future.moves.urllib.request.AbstractDigestAuthHandler.get_entity_digest (Runtime class dictionary)
- future.moves.urllib.request.AbstractDigestAuthHandler — DECLARES_METHOD → future.moves.urllib.request.AbstractDigestAuthHandler.http_error_auth_reqed (Runtime class dictionary)
- future.moves.urllib.request.AbstractDigestAuthHandler — DECLARES_METHOD → future.moves.urllib.request.AbstractDigestAuthHandler.reset_retry_count (Runtime class dictionary)
- future.moves.urllib.request.AbstractDigestAuthHandler — DECLARES_METHOD → future.moves.urllib.request.AbstractDigestAuthHandler.retry_http_digest_auth (Runtime class dictionary)
- future.moves.urllib.request.AbstractHTTPHandler — DECLARES_METHOD → future.moves.urllib.request.AbstractHTTPHandler.do_open (Runtime class dictionary)
- future.moves.urllib.request.AbstractHTTPHandler — DECLARES_METHOD → future.moves.urllib.request.AbstractHTTPHandler.do_request_ (Runtime class dictionary)
- future.moves.urllib.request.AbstractHTTPHandler — DECLARES_METHOD → future.moves.urllib.request.AbstractHTTPHandler.set_http_debuglevel (Runtime class dictionary)
- future.moves.urllib.request.AbstractHTTPHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.BaseHandler — DECLARES_METHOD → future.moves.urllib.request.BaseHandler.add_parent (Runtime class dictionary)
- future.moves.urllib.request.BaseHandler — DECLARES_METHOD → future.moves.urllib.request.BaseHandler.close (Runtime class dictionary)
- future.moves.urllib.request.CacheFTPHandler — DECLARES_METHOD → future.moves.urllib.request.CacheFTPHandler.check_cache (Runtime class dictionary)
- future.moves.urllib.request.CacheFTPHandler — DECLARES_METHOD → future.moves.urllib.request.CacheFTPHandler.clear_cache (Runtime class dictionary)
- future.moves.urllib.request.CacheFTPHandler — DECLARES_METHOD → future.moves.urllib.request.CacheFTPHandler.connect_ftp (Runtime class dictionary)
- future.moves.urllib.request.CacheFTPHandler — DECLARES_METHOD → future.moves.urllib.request.CacheFTPHandler.setMaxConns (Runtime class dictionary)
- future.moves.urllib.request.CacheFTPHandler — DECLARES_METHOD → future.moves.urllib.request.CacheFTPHandler.setTimeout (Runtime class dictionary)
- future.moves.urllib.request.CacheFTPHandler — INHERITS → urllib2.FTPHandler (Runtime class __bases__)
- future.moves.urllib.request.FTPHandler — DECLARES_METHOD → future.moves.urllib.request.FTPHandler.connect_ftp (Runtime class dictionary)
- future.moves.urllib.request.FTPHandler — DECLARES_METHOD → future.moves.urllib.request.FTPHandler.ftp_open (Runtime class dictionary)
- future.moves.urllib.request.FTPHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.FancyURLopener — DECLARES_METHOD → future.moves.urllib.request.FancyURLopener.get_user_passwd (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener — DECLARES_METHOD → future.moves.urllib.request.FancyURLopener.http_error_301 (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener — DECLARES_METHOD → future.moves.urllib.request.FancyURLopener.http_error_302 (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener — DECLARES_METHOD → future.moves.urllib.request.FancyURLopener.http_error_303 (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener — DECLARES_METHOD → future.moves.urllib.request.FancyURLopener.http_error_307 (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener — DECLARES_METHOD → future.moves.urllib.request.FancyURLopener.http_error_401 (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener — DECLARES_METHOD → future.moves.urllib.request.FancyURLopener.http_error_407 (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener — DECLARES_METHOD → future.moves.urllib.request.FancyURLopener.http_error_default (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener — DECLARES_METHOD → future.moves.urllib.request.FancyURLopener.prompt_user_passwd (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener — DECLARES_METHOD → future.moves.urllib.request.FancyURLopener.redirect_internal (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener — DECLARES_METHOD → future.moves.urllib.request.FancyURLopener.retry_http_basic_auth (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener — DECLARES_METHOD → future.moves.urllib.request.FancyURLopener.retry_https_basic_auth (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener — DECLARES_METHOD → future.moves.urllib.request.FancyURLopener.retry_proxy_http_basic_auth (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener — DECLARES_METHOD → future.moves.urllib.request.FancyURLopener.retry_proxy_https_basic_auth (Runtime class dictionary)
- future.moves.urllib.request.FancyURLopener — INHERITS → urllib.URLopener (Runtime class __bases__)
- future.moves.urllib.request.FileHandler — DECLARES_METHOD → future.moves.urllib.request.FileHandler.file_open (Runtime class dictionary)
- future.moves.urllib.request.FileHandler — DECLARES_METHOD → future.moves.urllib.request.FileHandler.get_names (Runtime class dictionary)
- future.moves.urllib.request.FileHandler — DECLARES_METHOD → future.moves.urllib.request.FileHandler.open_local_file (Runtime class dictionary)
- future.moves.urllib.request.FileHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPBasicAuthHandler — DECLARES_METHOD → future.moves.urllib.request.HTTPBasicAuthHandler.http_error_401 (Runtime class dictionary)
- future.moves.urllib.request.HTTPBasicAuthHandler — INHERITS → urllib2.AbstractBasicAuthHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPBasicAuthHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPCookieProcessor — DECLARES_METHOD → future.moves.urllib.request.HTTPCookieProcessor.http_request (Runtime class dictionary)
- future.moves.urllib.request.HTTPCookieProcessor — DECLARES_METHOD → future.moves.urllib.request.HTTPCookieProcessor.http_response (Runtime class dictionary)
- future.moves.urllib.request.HTTPCookieProcessor — DECLARES_METHOD → future.moves.urllib.request.HTTPCookieProcessor.https_request (Runtime class dictionary)
- future.moves.urllib.request.HTTPCookieProcessor — DECLARES_METHOD → future.moves.urllib.request.HTTPCookieProcessor.https_response (Runtime class dictionary)
- future.moves.urllib.request.HTTPCookieProcessor — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPDefaultErrorHandler — DECLARES_METHOD → future.moves.urllib.request.HTTPDefaultErrorHandler.http_error_default (Runtime class dictionary)
- future.moves.urllib.request.HTTPDefaultErrorHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPDigestAuthHandler — DECLARES_METHOD → future.moves.urllib.request.HTTPDigestAuthHandler.http_error_401 (Runtime class dictionary)
- future.moves.urllib.request.HTTPDigestAuthHandler — INHERITS → urllib2.AbstractDigestAuthHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPDigestAuthHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPErrorProcessor — DECLARES_METHOD → future.moves.urllib.request.HTTPErrorProcessor.http_response (Runtime class dictionary)
- future.moves.urllib.request.HTTPErrorProcessor — DECLARES_METHOD → future.moves.urllib.request.HTTPErrorProcessor.https_response (Runtime class dictionary)
- future.moves.urllib.request.HTTPErrorProcessor — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPError — DECLARES_METHOD → future.moves.urllib.request.HTTPError._HTTPError__super_init (Runtime class dictionary)
- future.moves.urllib.request.HTTPError — DECLARES_METHOD → future.moves.urllib.request.HTTPError.info (Runtime class dictionary)
- future.moves.urllib.request.HTTPError — DECLARES_PROPERTY → future.moves.urllib.request.HTTPError.reason (Runtime property descriptor)
- future.moves.urllib.request.HTTPError — INHERITS → urllib.addinfourl (Runtime class __bases__)
- future.moves.urllib.request.HTTPError — INHERITS → urllib2.URLError (Runtime class __bases__)
- future.moves.urllib.request.HTTPHandler — DECLARES_METHOD → future.moves.urllib.request.HTTPHandler.http_open (Runtime class dictionary)
- future.moves.urllib.request.HTTPHandler — DECLARES_METHOD → future.moves.urllib.request.HTTPHandler.http_request (Runtime class dictionary)
- future.moves.urllib.request.HTTPHandler — INHERITS → urllib2.AbstractHTTPHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPPasswordMgrWithDefaultRealm — DECLARES_METHOD → future.moves.urllib.request.HTTPPasswordMgrWithDefaultRealm.find_user_password (Runtime class dictionary)
- future.moves.urllib.request.HTTPPasswordMgrWithDefaultRealm — INHERITS → urllib2.HTTPPasswordMgr (Runtime class __bases__)
- future.moves.urllib.request.HTTPPasswordMgr — DECLARES_METHOD → future.moves.urllib.request.HTTPPasswordMgr.add_password (Runtime class dictionary)
- future.moves.urllib.request.HTTPPasswordMgr — DECLARES_METHOD → future.moves.urllib.request.HTTPPasswordMgr.find_user_password (Runtime class dictionary)
- future.moves.urllib.request.HTTPPasswordMgr — DECLARES_METHOD → future.moves.urllib.request.HTTPPasswordMgr.is_suburi (Runtime class dictionary)
- future.moves.urllib.request.HTTPPasswordMgr — DECLARES_METHOD → future.moves.urllib.request.HTTPPasswordMgr.reduce_uri (Runtime class dictionary)
- future.moves.urllib.request.HTTPRedirectHandler — DECLARES_METHOD → future.moves.urllib.request.HTTPRedirectHandler.http_error_301 (Runtime class dictionary)
- future.moves.urllib.request.HTTPRedirectHandler — DECLARES_METHOD → future.moves.urllib.request.HTTPRedirectHandler.http_error_302 (Runtime class dictionary)
- future.moves.urllib.request.HTTPRedirectHandler — DECLARES_METHOD → future.moves.urllib.request.HTTPRedirectHandler.http_error_303 (Runtime class dictionary)
- future.moves.urllib.request.HTTPRedirectHandler — DECLARES_METHOD → future.moves.urllib.request.HTTPRedirectHandler.http_error_307 (Runtime class dictionary)
- future.moves.urllib.request.HTTPRedirectHandler — DECLARES_METHOD → future.moves.urllib.request.HTTPRedirectHandler.redirect_request (Runtime class dictionary)
- future.moves.urllib.request.HTTPRedirectHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.HTTPSHandler — DECLARES_METHOD → future.moves.urllib.request.HTTPSHandler.https_open (Runtime class dictionary)
- future.moves.urllib.request.HTTPSHandler — DECLARES_METHOD → future.moves.urllib.request.HTTPSHandler.https_request (Runtime class dictionary)
- future.moves.urllib.request.HTTPSHandler — INHERITS → urllib2.AbstractHTTPHandler (Runtime class __bases__)
- future.moves.urllib.request.OpenerDirector — DECLARES_METHOD → future.moves.urllib.request.OpenerDirector._call_chain (Runtime class dictionary)
- future.moves.urllib.request.OpenerDirector — DECLARES_METHOD → future.moves.urllib.request.OpenerDirector._open (Runtime class dictionary)
- future.moves.urllib.request.OpenerDirector — DECLARES_METHOD → future.moves.urllib.request.OpenerDirector.add_handler (Runtime class dictionary)
- future.moves.urllib.request.OpenerDirector — DECLARES_METHOD → future.moves.urllib.request.OpenerDirector.close (Runtime class dictionary)
- future.moves.urllib.request.OpenerDirector — DECLARES_METHOD → future.moves.urllib.request.OpenerDirector.error (Runtime class dictionary)
- future.moves.urllib.request.OpenerDirector — DECLARES_METHOD → future.moves.urllib.request.OpenerDirector.open (Runtime class dictionary)
- future.moves.urllib.request.ProxyBasicAuthHandler — DECLARES_METHOD → future.moves.urllib.request.ProxyBasicAuthHandler.http_error_407 (Runtime class dictionary)
- future.moves.urllib.request.ProxyBasicAuthHandler — INHERITS → urllib2.AbstractBasicAuthHandler (Runtime class __bases__)
- future.moves.urllib.request.ProxyBasicAuthHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.ProxyDigestAuthHandler — DECLARES_METHOD → future.moves.urllib.request.ProxyDigestAuthHandler.http_error_407 (Runtime class dictionary)
- future.moves.urllib.request.ProxyDigestAuthHandler — INHERITS → urllib2.AbstractDigestAuthHandler (Runtime class __bases__)
- future.moves.urllib.request.ProxyDigestAuthHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.ProxyHandler — DECLARES_METHOD → future.moves.urllib.request.ProxyHandler.proxy_open (Runtime class dictionary)
- future.moves.urllib.request.ProxyHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.add_data (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.add_header (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.add_unredirected_header (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.get_data (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.get_full_url (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.get_header (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.get_host (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.get_method (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.get_origin_req_host (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.get_selector (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.get_type (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.has_data (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.has_header (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.has_proxy (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.header_items (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.is_unverifiable (Runtime class dictionary)
- future.moves.urllib.request.Request — DECLARES_METHOD → future.moves.urllib.request.Request.set_proxy (Runtime class dictionary)
- future.moves.urllib.request.URLError — INHERITS → exceptions.IOError (Runtime class __bases__)
- future.moves.urllib.request.URLopener — DECLARES_METHOD → future.moves.urllib.request.URLopener.addheader (Runtime class dictionary)
- future.moves.urllib.request.URLopener — DECLARES_METHOD → future.moves.urllib.request.URLopener.cleanup (Runtime class dictionary)
- future.moves.urllib.request.URLopener — DECLARES_METHOD → future.moves.urllib.request.URLopener.close (Runtime class dictionary)
- future.moves.urllib.request.URLopener — DECLARES_METHOD → future.moves.urllib.request.URLopener.http_error (Runtime class dictionary)
- future.moves.urllib.request.URLopener — DECLARES_METHOD → future.moves.urllib.request.URLopener.http_error_default (Runtime class dictionary)
- future.moves.urllib.request.URLopener — DECLARES_METHOD → future.moves.urllib.request.URLopener.open (Runtime class dictionary)
- future.moves.urllib.request.URLopener — DECLARES_METHOD → future.moves.urllib.request.URLopener.open_data (Runtime class dictionary)
- future.moves.urllib.request.URLopener — DECLARES_METHOD → future.moves.urllib.request.URLopener.open_file (Runtime class dictionary)
- future.moves.urllib.request.URLopener — DECLARES_METHOD → future.moves.urllib.request.URLopener.open_ftp (Runtime class dictionary)
- future.moves.urllib.request.URLopener — DECLARES_METHOD → future.moves.urllib.request.URLopener.open_http (Runtime class dictionary)
- future.moves.urllib.request.URLopener — DECLARES_METHOD → future.moves.urllib.request.URLopener.open_https (Runtime class dictionary)
- future.moves.urllib.request.URLopener — DECLARES_METHOD → future.moves.urllib.request.URLopener.open_local_file (Runtime class dictionary)
- future.moves.urllib.request.URLopener — DECLARES_METHOD → future.moves.urllib.request.URLopener.open_unknown (Runtime class dictionary)
- future.moves.urllib.request.URLopener — DECLARES_METHOD → future.moves.urllib.request.URLopener.open_unknown_proxy (Runtime class dictionary)
- future.moves.urllib.request.URLopener — DECLARES_METHOD → future.moves.urllib.request.URLopener.retrieve (Runtime class dictionary)
- future.moves.urllib.request.UnknownHandler — DECLARES_METHOD → future.moves.urllib.request.UnknownHandler.unknown_open (Runtime class dictionary)
- future.moves.urllib.request.UnknownHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- future.moves.urllib.request.addinfourl — DECLARES_METHOD → future.moves.urllib.request.addinfourl.getcode (Runtime class dictionary)
- future.moves.urllib.request.addinfourl — DECLARES_METHOD → future.moves.urllib.request.addinfourl.geturl (Runtime class dictionary)
- future.moves.urllib.request.addinfourl — DECLARES_METHOD → future.moves.urllib.request.addinfourl.info (Runtime class dictionary)
- future.moves.urllib.request.addinfourl — INHERITS → urllib.addbase (Runtime class __bases__)
- future.moves.urllib.request.ftpwrapper — DECLARES_METHOD → future.moves.urllib.request.ftpwrapper.close (Runtime class dictionary)
- future.moves.urllib.request.ftpwrapper — DECLARES_METHOD → future.moves.urllib.request.ftpwrapper.endtransfer (Runtime class dictionary)
- future.moves.urllib.request.ftpwrapper — DECLARES_METHOD → future.moves.urllib.request.ftpwrapper.file_close (Runtime class dictionary)
- future.moves.urllib.request.ftpwrapper — DECLARES_METHOD → future.moves.urllib.request.ftpwrapper.init (Runtime class dictionary)
- future.moves.urllib.request.ftpwrapper — DECLARES_METHOD → future.moves.urllib.request.ftpwrapper.real_close (Runtime class dictionary)
- future.moves.urllib.request.ftpwrapper — DECLARES_METHOD → future.moves.urllib.request.ftpwrapper.retrfile (Runtime class dictionary)
- future.moves.urllib.request.suspend_hooks — INHERITS → __builtin__.object (Runtime class __bases__)
- future.moves.urllib.request — IMPORTS → base64 (Runtime module namespace reference)
- future.moves.urllib.request — IMPORTS → bisect (Runtime module namespace reference)
- future.moves.urllib.request — IMPORTS → hashlib (Runtime module namespace reference)
- future.moves.urllib.request — IMPORTS → httplib (Runtime module namespace reference)
- future.moves.urllib.request — IMPORTS → mimetools (Runtime module namespace reference)
- future.moves.urllib.request — IMPORTS → os (Runtime module namespace reference)
- future.moves.urllib.request — IMPORTS → posixpath (Runtime module namespace reference)
- future.moves.urllib.request — IMPORTS → random (Runtime module namespace reference)
- future.moves.urllib.request — IMPORTS → re (Runtime module namespace reference)
- future.moves.urllib.request — IMPORTS → socket (Runtime module namespace reference)
- future.moves.urllib.request — IMPORTS → ssl (Runtime module namespace reference)
- future.moves.urllib.request — IMPORTS → sys (Runtime module namespace reference)
- future.moves.urllib.request — IMPORTS → time (Runtime module namespace reference)
- future.moves.urllib.request — IMPORTS → warnings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:40Z | runtime_introspection | Read-only REPL inventory: 191 symbols and 156 relationships.
