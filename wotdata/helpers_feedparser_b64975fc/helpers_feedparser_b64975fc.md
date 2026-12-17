# helpers.feedparser runtime API

- Module: helpers.feedparser
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:27Z
- Symbols: 368
- Resources: 0

## Runtime symbols

### helpers.feedparser

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 142, 
  "attribute_names": [
    "ACCEPTABLE_URI_SCHEMES", 
    "ACCEPT_HEADER", 
    "BeautifulSoup", 
    "CharacterEncodingOverride", 
    "CharacterEncodingUnknown", 
    "EndBracketMatch", 
    "FeedParserDict", 
    "HTTPDefaultErrorHandler", 
    "HTTPDigestAuthHandler", 
    "HTTPRedirectHandler", 
    "NonXMLContentType", 
    "PARSE_MICROFORMATS", 
    "PREFERRED_TIDY_INTERFACES", 
    "PREFERRED_XML_PARSERS", 
    "RESOLVE_RELATIVE_URIS", 
    "Request", 
    "SANITIZE_HTML", 
    "SUPPORTED_VERSIONS", 
    "TIDY_MARKUP", 
    "ThingsNobodyCaresAboutButMe", 
    "USER_AGENT", 
    "UndeclaredNamespace", 
    "_BaseHTMLProcessor", 
    "_EndBracketRegEx", 
    "_FeedParserMixin", 
    "_FeedURLHandler", 
    "_HTMLSanitizer", 
    "_LooseFeedParser", 
    "_MicroformatsParser", 
    "_RelativeURIResolver", 
    "_SGML_AVAILABLE", 
    "_StrictFeedParser", 
    "_StringIO", 
    "_UTF32_AVAILABLE", 
    "_XML_AVAILABLE", 
    "_base64decode", 
    "_build_urllib2_request", 
    "_convert_to_idn", 
    "_cp1252", 
    "_date_handlers", 
    "_getCharacterEncoding", 
    "_greek_date_format_re", 
    "_greek_months", 
    "_greek_wdays", 
    "_hostprog", 
    "_hungarian_date_format_re", 
    "_hungarian_months", 
    "_iso8601_matches", 
    "_iso8601_re", 
    "_iso8601_tmpl", 
    "_korean_am", 
    "_korean_day", 
    "_korean_month", 
    "_korean_nate_date_re", 
    "_korean_onblog_date_re", 
    "_korean_pm", 
    "_korean_year", 
    "_l2bytes", 
    "_makeSafeAbsoluteURI", 
    "_maketrans", 
    "_open_resource", 
    "_parseMicroformats", 
    "_parse_date", 
    "_parse_date_asctime", 
    "_parse_date_greek", 
    "_parse_date_hungarian", 
    "_parse_date_iso8601", 
    "_parse_date_nate", 
    "_parse_date_onblog", 
    "_parse_date_perforce", 
    "_parse_date_rfc822", 
    "_parse_date_w3dtf", 
    "_resolveRelativeURIs", 
    "_rfc822_date", 
    "_rfc822_day", 
    "_rfc822_dayname", 
    "_rfc822_daynames", 
    "_rfc822_hour", 
    "_rfc822_match", 
    "_rfc822_month", 
    "_rfc822_months", 
    "_rfc822_time", 
    "_rfc822_tz", 
    "_rfc822_tznames", 
    "_rfc822_year", 
    "_s2bytes", 
    "_sanitizeHTML", 
    "_splithost", 
    "_splittype", 
    "_splituser", 
    "_stripDoctype", 
    "_toUTF8", 
    "_typeprog", 
    "_urifixer", 
    "_urljoin", 
    "_userprog", 
    "_xmlescape", 
    "absolute_import", 
    "attrfind", 
    "base64", 
    "base64compat", 
    "basestring", 
    "binascii", 
    "build_opener", 
    "cgi", 
    "chardet", 
    "charref", 
    "codecs", 
    "copy", 
    "datetime", 
    "endbracket", 
    "entitydefs", 
    "entityref", 
    "gzip", 
    "incomplete", 
    "interesting", 
    "lfilter", 
    "listitems", 
    "lmap", 
    "name2codepoint", 
    "parse", 
    "re", 
    "registerDateHandler", 
    "rfc822", 
    "sgmllib", 
    "shorttag", 
    "shorttagopen", 
    "starttagopen", 
    "string", 
    "struct", 
    "tagfind", 
    "time", 
    "unichr", 
    "unicode", 
    "urljoin", 
    "urlparse", 
    "urlsplit", 
    "urlunparse", 
    "urlunsplit", 
    "warnings", 
    "xml", 
    "zlib"
  ]
}

### helpers.feedparser.ACCEPT_HEADER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.feedparser.BeautifulSoup

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### helpers.feedparser.CharacterEncodingOverride

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "helpers.feedparser.ThingsNobodyCaresAboutButMe"
  ]
}

### helpers.feedparser.CharacterEncodingUnknown

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "helpers.feedparser.ThingsNobodyCaresAboutButMe"
  ]
}

### helpers.feedparser.EndBracketMatch

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "start"
  ], 
  "bases": []
}

### helpers.feedparser.EndBracketMatch.start

- Kind: method
- Signature: (self, n)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.EndBracketMatch", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "n"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser.FeedParserDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "get", 
    "has_key", 
    "keymap", 
    "setdefault"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### helpers.feedparser.FeedParserDict.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.FeedParserDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser.FeedParserDict.has_key

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.FeedParserDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser.FeedParserDict.setdefault

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.FeedParserDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser.HTTPDefaultErrorHandler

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

### helpers.feedparser.HTTPDefaultErrorHandler.http_error_default

- Kind: method
- Signature: (self, req, fp, code, msg, hdrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.HTTPDefaultErrorHandler", 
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

### helpers.feedparser.HTTPDigestAuthHandler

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

### helpers.feedparser.HTTPDigestAuthHandler.http_error_401

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.HTTPDigestAuthHandler", 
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

### helpers.feedparser.HTTPRedirectHandler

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

### helpers.feedparser.HTTPRedirectHandler.http_error_301

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.HTTPRedirectHandler", 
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

### helpers.feedparser.HTTPRedirectHandler.http_error_302

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.HTTPRedirectHandler", 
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

### helpers.feedparser.HTTPRedirectHandler.http_error_303

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.HTTPRedirectHandler", 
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

### helpers.feedparser.HTTPRedirectHandler.http_error_307

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.HTTPRedirectHandler", 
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

### helpers.feedparser.HTTPRedirectHandler.redirect_request

- Kind: method
- Signature: (self, req, fp, code, msg, headers, newurl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.HTTPRedirectHandler", 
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

### helpers.feedparser.NonXMLContentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "helpers.feedparser.ThingsNobodyCaresAboutButMe"
  ]
}

### helpers.feedparser.PARSE_MICROFORMATS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.feedparser.RESOLVE_RELATIVE_URIS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.feedparser.Request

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

### helpers.feedparser.Request.add_data

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.add_header

- Kind: method
- Signature: (self, key, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.add_unredirected_header

- Kind: method
- Signature: (self, key, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.get_data

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.get_full_url

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.get_header

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.get_host

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.get_method

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.get_origin_req_host

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.get_selector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.get_type

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.has_data

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.has_header

- Kind: method
- Signature: (self, header_name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.has_proxy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.header_items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.is_unverifiable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.Request.set_proxy

- Kind: method
- Signature: (self, host, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser.Request", 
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

### helpers.feedparser.SANITIZE_HTML

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.feedparser.TIDY_MARKUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.feedparser.ThingsNobodyCaresAboutButMe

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

### helpers.feedparser.USER_AGENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.feedparser.UndeclaredNamespace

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

### helpers.feedparser._BaseHTMLProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_BaseHTMLProcessor__parse_starttag", 
    "_new_declname_match", 
    "_scan_name", 
    "_shorttag_replace", 
    "bare_ampersand", 
    "convert_charref", 
    "convert_entityref", 
    "elements_no_end_tag", 
    "feed", 
    "goahead", 
    "handle_charref", 
    "handle_comment", 
    "handle_data", 
    "handle_decl", 
    "handle_entityref", 
    "handle_pi", 
    "normalize_attrs", 
    "output", 
    "parse_declaration", 
    "parse_starttag", 
    "reset", 
    "special", 
    "unknown_endtag", 
    "unknown_starttag"
  ], 
  "bases": [
    "sgmllib.SGMLParser"
  ]
}

### helpers.feedparser._BaseHTMLProcessor._BaseHTMLProcessor__parse_starttag

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "i"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor._new_declname_match

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

match(string[, pos[, endpos]]) --> match object or None.
    Matches zero or more characters at the beginning of the string

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "match(string[, pos[, endpos]]) --> match object or None.\n    Matches zero or more characters at the beginning of the string", 
    "kind": "native_callable"
  }
}

### helpers.feedparser._BaseHTMLProcessor._scan_name

- Kind: method
- Signature: (self, i, declstartpos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "i", 
      "declstartpos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2085, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor._shorttag_replace

- Kind: method
- Signature: (self, match)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "match"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.convert_charref

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.convert_entityref

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.feed

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.goahead

- Kind: method
- Signature: (self, end)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "end"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/sgmllib.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.handle_charref

- Kind: method
- Signature: (self, ref)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ref"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.handle_comment

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.handle_data

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2061, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.handle_decl

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.handle_entityref

- Kind: method
- Signature: (self, ref)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ref"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.handle_pi

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.normalize_attrs

- Kind: method
- Signature: (self, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.output

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.parse_declaration

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "i"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.parse_starttag

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "i"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.unknown_endtag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._BaseHTMLProcessor.unknown_starttag

- Kind: method
- Signature: (self, tag, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._BaseHTMLProcessor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tag", 
      "attrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._EndBracketRegEx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "search"
  ], 
  "bases": []
}

### helpers.feedparser._EndBracketRegEx.search

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._EndBracketRegEx", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "target", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 202, 
  "attribute_names": [
    "_addTag", 
    "_addXFN", 
    "_cdf_common", 
    "_end_abstract", 
    "_end_author", 
    "_end_body", 
    "_end_category", 
    "_end_channel", 
    "_end_content", 
    "_end_content_encoded", 
    "_end_contributor", 
    "_end_copyright", 
    "_end_created", 
    "_end_creativeCommons_license", 
    "_end_creativecommons_license", 
    "_end_dc_author", 
    "_end_dc_contributor", 
    "_end_dc_creator", 
    "_end_dc_date", 
    "_end_dc_description", 
    "_end_dc_language", 
    "_end_dc_publisher", 
    "_end_dc_rights", 
    "_end_dc_subject", 
    "_end_dc_title", 
    "_end_dcterms_created", 
    "_end_dcterms_issued", 
    "_end_dcterms_modified", 
    "_end_description", 
    "_end_email", 
    "_end_entry", 
    "_end_expirationdate", 
    "_end_feed", 
    "_end_feedburner_browserfriendly", 
    "_end_fullitem", 
    "_end_generator", 
    "_end_guid", 
    "_end_height", 
    "_end_homepage", 
    "_end_id", 
    "_end_image", 
    "_end_info", 
    "_end_issued", 
    "_end_item", 
    "_end_itunes_author", 
    "_end_itunes_block", 
    "_end_itunes_category", 
    "_end_itunes_email", 
    "_end_itunes_explicit", 
    "_end_itunes_keywords", 
    "_end_itunes_name", 
    "_end_itunes_owner", 
    "_end_itunes_subtitle", 
    "_end_itunes_summary", 
    "_end_keywords", 
    "_end_language", 
    "_end_lastbuilddate", 
    "_end_link", 
    "_end_managingeditor", 
    "_end_media_category", 
    "_end_media_player", 
    "_end_media_thumbnail", 
    "_end_media_title", 
    "_end_modified", 
    "_end_name", 
    "_end_newlocation", 
    "_end_pubdate", 
    "_end_published", 
    "_end_rights", 
    "_end_source", 
    "_end_subtitle", 
    "_end_summary", 
    "_end_tagline", 
    "_end_textInput", 
    "_end_textinput", 
    "_end_title", 
    "_end_updated", 
    "_end_uri", 
    "_end_url", 
    "_end_webmaster", 
    "_end_width", 
    "_end_xhtml_body", 
    "_getAttribute", 
    "_getContext", 
    "_isBase64", 
    "_itsAnHrefDamnIt", 
    "_mapToStandardPrefix", 
    "_matchnamespaces", 
    "_normalize_attributes", 
    "_save", 
    "_save_author", 
    "_save_contributor", 
    "_start_abstract", 
    "_start_admin_errorreportsto", 
    "_start_admin_generatoragent", 
    "_start_author", 
    "_start_body", 
    "_start_category", 
    "_start_cc_license", 
    "_start_channel", 
    "_start_cloud", 
    "_start_content", 
    "_start_content_encoded", 
    "_start_contributor", 
    "_start_copyright", 
    "_start_created", 
    "_start_creativeCommons_license", 
    "_start_creativecommons_license", 
    "_start_dc_author", 
    "_start_dc_contributor", 
    "_start_dc_creator", 
    "_start_dc_date", 
    "_start_dc_description", 
    "_start_dc_language", 
    "_start_dc_publisher", 
    "_start_dc_rights", 
    "_start_dc_subject", 
    "_start_dc_title", 
    "_start_dcterms_created", 
    "_start_dcterms_issued", 
    "_start_dcterms_modified", 
    "_start_description", 
    "_start_email", 
    "_start_enclosure", 
    "_start_entry", 
    "_start_expirationdate", 
    "_start_feed", 
    "_start_feedburner_browserfriendly", 
    "_start_fullitem", 
    "_start_generator", 
    "_start_guid", 
    "_start_height", 
    "_start_homepage", 
    "_start_id", 
    "_start_image", 
    "_start_info", 
    "_start_issued", 
    "_start_item", 
    "_start_itunes_author", 
    "_start_itunes_category", 
    "_start_itunes_email", 
    "_start_itunes_image", 
    "_start_itunes_link", 
    "_start_itunes_name", 
    "_start_itunes_owner", 
    "_start_itunes_subtitle", 
    "_start_itunes_summary", 
    "_start_keywords", 
    "_start_language", 
    "_start_lastbuilddate", 
    "_start_link", 
    "_start_managingeditor", 
    "_start_media_category", 
    "_start_media_content", 
    "_start_media_player", 
    "_start_media_thumbnail", 
    "_start_media_title", 
    "_start_modified", 
    "_start_name", 
    "_start_newlocation", 
    "_start_pubdate", 
    "_start_published", 
    "_start_rights", 
    "_start_rss", 
    "_start_source", 
    "_start_subtitle", 
    "_start_summary", 
    "_start_tagline", 
    "_start_textInput", 
    "_start_textinput", 
    "_start_title", 
    "_start_updated", 
    "_start_uri", 
    "_start_url", 
    "_start_webmaster", 
    "_start_width", 
    "_start_xhtml_body", 
    "_sync_author_detail", 
    "can_be_relative_uri", 
    "can_contain_dangerous_markup", 
    "can_contain_relative_uris", 
    "decodeEntities", 
    "handle_charref", 
    "handle_comment", 
    "handle_data", 
    "handle_decl", 
    "handle_entityref", 
    "handle_pi", 
    "html_types", 
    "lookslikehtml", 
    "mapContentType", 
    "namespaces", 
    "parse_declaration", 
    "pop", 
    "popContent", 
    "push", 
    "pushContent", 
    "resolveURI", 
    "strattrs", 
    "trackNamespace", 
    "unknown_endtag", 
    "unknown_starttag"
  ], 
  "bases": []
}

### helpers.feedparser._FeedParserMixin._addTag

- Kind: method
- Signature: (self, term, scheme, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "term", 
      "scheme", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._addXFN

- Kind: method
- Signature: (self, relationships, href, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "relationships", 
      "href", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._cdf_common

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_abstract

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_author

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_body

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_category

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_channel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_content

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_content_encoded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_contributor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_copyright

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_created

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_creativeCommons_license

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_creativecommons_license

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_dc_author

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_dc_contributor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_dc_creator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_dc_date

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_dc_description

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_dc_language

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_dc_publisher

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_dc_rights

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_dc_subject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_dc_title

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_dcterms_created

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_dcterms_issued

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_dcterms_modified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_description

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_email

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_entry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_expirationdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_feed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_feedburner_browserfriendly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_fullitem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_generator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_guid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_height

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_homepage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_id

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_image

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_info

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_issued

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_item

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_itunes_author

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_itunes_block

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_itunes_category

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_itunes_email

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_itunes_explicit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_itunes_keywords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_itunes_name

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_itunes_owner

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_itunes_subtitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_itunes_summary

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_keywords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_language

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_lastbuilddate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_link

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_managingeditor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_media_category

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_media_player

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_media_thumbnail

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_media_title

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_modified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_name

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_newlocation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_pubdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_published

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_rights

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_source

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_subtitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_summary

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_tagline

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_textInput

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_textinput

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_title

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_updated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_uri

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_url

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_webmaster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_width

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._end_xhtml_body

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._getAttribute

- Kind: method
- Signature: (self, attrsD, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attrsD", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._isBase64

- Kind: method
- Signature: (self, attrsD, contentparams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "attrsD", 
      "contentparams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._itsAnHrefDamnIt

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._mapToStandardPrefix

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._normalize_attributes

- Kind: method
- Signature: (self, kv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "kv"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._save

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "value", 
      "overwrite"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._save_author

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "value", 
      "prefix"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "author"
    ], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._save_contributor

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_abstract

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_admin_errorreportsto

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_admin_generatoragent

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_author

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_body

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_category

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_cc_license

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_channel

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_cloud

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_content

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_content_encoded

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_contributor

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_copyright

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_created

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_creativeCommons_license

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_creativecommons_license

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_dc_author

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_dc_contributor

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_dc_creator

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_dc_date

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_dc_description

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_dc_language

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_dc_publisher

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_dc_rights

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_dc_subject

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_dc_title

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_dcterms_created

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_dcterms_issued

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_dcterms_modified

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_description

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_email

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_enclosure

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_entry

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_expirationdate

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_feed

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_feedburner_browserfriendly

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_fullitem

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_generator

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_guid

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_height

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_homepage

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_id

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_image

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_info

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_issued

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_item

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_itunes_author

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_itunes_category

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_itunes_email

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_itunes_image

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_itunes_link

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_itunes_name

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_itunes_owner

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_itunes_subtitle

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_itunes_summary

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_keywords

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_language

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_lastbuilddate

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_link

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_managingeditor

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_media_category

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_media_content

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_media_player

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1818, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_media_thumbnail

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_media_title

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_modified

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_name

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_newlocation

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_pubdate

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_published

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_rights

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_rss

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_source

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_subtitle

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_summary

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_tagline

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_textInput

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_textinput

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_title

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_updated

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_uri

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_url

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_webmaster

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_width

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._start_xhtml_body

- Kind: method
- Signature: (self, attrsD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrsD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin._sync_author_detail

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "author"
    ], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.decodeEntities

- Kind: method
- Signature: (self, element, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "element", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.handle_charref

- Kind: method
- Signature: (self, ref)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ref"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 795, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.handle_comment

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.handle_data

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "text", 
      "escape"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.handle_decl

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.handle_entityref

- Kind: method
- Signature: (self, ref)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ref"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.handle_pi

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.lookslikehtml

- Kind: method
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.mapContentType

- Kind: method
- Signature: (self, contentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.parse_declaration

- Kind: method
- Signature: (self, i)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "i"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "element", 
      "stripWhitespace"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 908, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.popContent

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.push

- Kind: method
- Signature: (self, element, expectingText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "element", 
      "expectingText"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.pushContent

- Kind: method
- Signature: (self, tag, attrsD, defaultContentType, expectingText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "tag", 
      "attrsD", 
      "defaultContentType", 
      "expectingText"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.resolveURI

- Kind: method
- Signature: (self, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uri"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.strattrs

- Kind: method
- Signature: (self, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.trackNamespace

- Kind: method
- Signature: (self, prefix, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "uri"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.unknown_endtag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedParserMixin.unknown_starttag

- Kind: method
- Signature: (self, tag, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedParserMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tag", 
      "attrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedURLHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "http_error_300", 
    "http_error_301", 
    "http_error_302", 
    "http_error_303", 
    "http_error_307", 
    "http_error_401", 
    "http_error_default"
  ], 
  "bases": [
    "urllib2.HTTPDigestAuthHandler", 
    "urllib2.HTTPRedirectHandler", 
    "urllib2.HTTPDefaultErrorHandler"
  ]
}

### helpers.feedparser._FeedURLHandler.http_error_300

- Kind: method
- Signature: (self, req, fp, code, msg, hdrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedURLHandler", 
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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedURLHandler.http_error_301

- Kind: method
- Signature: (self, req, fp, code, msg, hdrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedURLHandler", 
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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedURLHandler.http_error_302

- Kind: method
- Signature: (self, req, fp, code, msg, hdrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedURLHandler", 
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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedURLHandler.http_error_303

- Kind: method
- Signature: (self, req, fp, code, msg, hdrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedURLHandler", 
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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedURLHandler.http_error_307

- Kind: method
- Signature: (self, req, fp, code, msg, hdrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedURLHandler", 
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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedURLHandler.http_error_401

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedURLHandler", 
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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2981, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._FeedURLHandler.http_error_default

- Kind: method
- Signature: (self, req, fp, code, msg, headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._FeedURLHandler", 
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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._HTMLSanitizer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "acceptable_attributes", 
    "acceptable_css_keywords", 
    "acceptable_css_properties", 
    "acceptable_elements", 
    "acceptable_svg_properties", 
    "handle_data", 
    "handle_decl", 
    "handle_pi", 
    "mathml_attributes", 
    "mathml_elements", 
    "parse_comment", 
    "reset", 
    "sanitize_style", 
    "svg_attr_map", 
    "svg_attributes", 
    "svg_elem_map", 
    "svg_elements", 
    "unacceptable_elements_with_end_tag", 
    "unknown_endtag", 
    "unknown_starttag", 
    "valid_css_values"
  ], 
  "bases": [
    "helpers.feedparser._BaseHTMLProcessor"
  ]
}

### helpers.feedparser._HTMLSanitizer.handle_data

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._HTMLSanitizer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._HTMLSanitizer.handle_decl

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._HTMLSanitizer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._HTMLSanitizer.handle_pi

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._HTMLSanitizer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2866, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._HTMLSanitizer.parse_comment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._HTMLSanitizer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "i", 
      "report"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._HTMLSanitizer.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._HTMLSanitizer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._HTMLSanitizer.sanitize_style

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._HTMLSanitizer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "style"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._HTMLSanitizer.unknown_endtag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._HTMLSanitizer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2851, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._HTMLSanitizer.unknown_starttag

- Kind: method
- Signature: (self, tag, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._HTMLSanitizer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tag", 
      "attrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._LooseFeedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "decodeEntities", 
    "strattrs"
  ], 
  "bases": [
    "helpers.feedparser._FeedParserMixin", 
    "helpers.feedparser._BaseHTMLProcessor"
  ]
}

### helpers.feedparser._LooseFeedParser.decodeEntities

- Kind: method
- Signature: (self, element, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._LooseFeedParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "element", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._LooseFeedParser.strattrs

- Kind: method
- Signature: (self, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._LooseFeedParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "attrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._MicroformatsParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "DATE", 
    "EMAIL", 
    "NODE", 
    "STRING", 
    "URI", 
    "findEnclosures", 
    "findTags", 
    "findVCards", 
    "findXFN", 
    "getPropertyValue", 
    "isProbablyDownloadable", 
    "known_binary_extensions", 
    "known_xfn_relationships", 
    "normalize", 
    "toISO8601", 
    "unique", 
    "vcardEscape", 
    "vcardFold"
  ], 
  "bases": []
}

### helpers.feedparser._MicroformatsParser.findEnclosures

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._MicroformatsParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._MicroformatsParser.findTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._MicroformatsParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._MicroformatsParser.findVCards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._MicroformatsParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "elmRoot", 
      "bAgentParsing"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._MicroformatsParser.findXFN

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._MicroformatsParser", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._MicroformatsParser.getPropertyValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._MicroformatsParser", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "elmRoot", 
      "sProperty", 
      "iPropertyType", 
      "bAllowMultiple", 
      "bAutoEscape"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "4", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._MicroformatsParser.isProbablyDownloadable

- Kind: method
- Signature: (self, elm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._MicroformatsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "elm"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._MicroformatsParser.normalize

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._MicroformatsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._MicroformatsParser.toISO8601

- Kind: method
- Signature: (self, dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._MicroformatsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._MicroformatsParser.unique

- Kind: method
- Signature: (self, aList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._MicroformatsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._MicroformatsParser.vcardEscape

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._MicroformatsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._MicroformatsParser.vcardFold

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._MicroformatsParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._RelativeURIResolver

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "relative_uris", 
    "resolveURI", 
    "unknown_starttag"
  ], 
  "bases": [
    "helpers.feedparser._BaseHTMLProcessor"
  ]
}

### helpers.feedparser._RelativeURIResolver.resolveURI

- Kind: method
- Signature: (self, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._RelativeURIResolver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uri"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._RelativeURIResolver.unknown_starttag

- Kind: method
- Signature: (self, tag, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._RelativeURIResolver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tag", 
      "attrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._SGML_AVAILABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.feedparser._StrictFeedParser

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "characters", 
    "endElementNS", 
    "error", 
    "fatalError", 
    "startElementNS", 
    "startPrefixMapping", 
    "warning"
  ], 
  "bases": [
    "helpers.feedparser._FeedParserMixin", 
    "xml.sax.handler.ContentHandler"
  ]
}

### helpers.feedparser._StrictFeedParser.characters

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._StrictFeedParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._StrictFeedParser.endElementNS

- Kind: method
- Signature: (self, name, qname)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._StrictFeedParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "qname"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._StrictFeedParser.error

- Kind: method
- Signature: (self, exc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._StrictFeedParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._StrictFeedParser.fatalError

- Kind: method
- Signature: (self, exc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._StrictFeedParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._StrictFeedParser.startElementNS

- Kind: method
- Signature: (self, name, qname, attrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._StrictFeedParser", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "qname", 
      "attrs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._StrictFeedParser.startPrefixMapping

- Kind: method
- Signature: (self, prefix, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._StrictFeedParser", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "uri"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._StrictFeedParser.warning

- Kind: method
- Signature: (self, exc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.feedparser._StrictFeedParser", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 1924, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._StringIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BytesIO([buffer]) -> object

Create a buffered I/O implementation using an in-memory bytes
buffer, ready for reading and writing.

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "close", 
    "closed", 
    "flush", 
    "getvalue", 
    "isatty", 
    "next", 
    "read", 
    "read1", 
    "readable", 
    "readinto", 
    "readline", 
    "readlines", 
    "seek", 
    "seekable", 
    "tell", 
    "truncate", 
    "writable", 
    "write", 
    "writelines"
  ], 
  "bases": [
    "_io._BufferedIOBase"
  ]
}

### helpers.feedparser._UTF32_AVAILABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.feedparser._XML_AVAILABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.feedparser._base64decode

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
    "filename": "scripts/common/Lib/base64.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._build_urllib2_request

- Kind: function
- Signature: (url, agent, etag, modified, referrer, auth, request_headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "url", 
      "agent", 
      "etag", 
      "modified", 
      "referrer", 
      "auth", 
      "request_headers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._convert_to_idn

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._getCharacterEncoding

- Kind: function
- Signature: (http_headers, xml_data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "http_headers", 
      "xml_data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._l2bytes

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._makeSafeAbsoluteURI

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "base", 
      "rel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._maketrans

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

maketrans(frm, to) -> string

Return a translation table (a string of 256 bytes long)
suitable for use in string.translate.  The strings frm and to
must be of the same length.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "maketrans(frm, to) -> string\n\nReturn a translation table (a string of 256 bytes long)\nsuitable for use in string.translate.  The strings frm and to\nmust be of the same length.", 
    "kind": "native_callable"
  }
}

### helpers.feedparser._open_resource

- Kind: function
- Signature: (url_file_stream_or_string, etag, modified, agent, referrer, handlers, request_headers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "url_file_stream_or_string", 
      "etag", 
      "modified", 
      "agent", 
      "referrer", 
      "handlers", 
      "request_headers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._parseMicroformats

- Kind: function
- Signature: (htmlSource, baseURI, encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "htmlSource", 
      "baseURI", 
      "encoding"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._parse_date

- Kind: function
- Signature: (dateString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._parse_date_asctime

- Kind: function
- Signature: (dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._parse_date_greek

- Kind: function
- Signature: (dateString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._parse_date_hungarian

- Kind: function
- Signature: (dateString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._parse_date_iso8601

- Kind: function
- Signature: (dateString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._parse_date_nate

- Kind: function
- Signature: (dateString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._parse_date_onblog

- Kind: function
- Signature: (dateString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._parse_date_perforce

- Kind: function
- Signature: (aDateString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "aDateString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._parse_date_rfc822

- Kind: function
- Signature: (dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dt"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._parse_date_w3dtf

- Kind: function
- Signature: (dateString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateString"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._resolveRelativeURIs

- Kind: function
- Signature: (htmlSource, baseURI, encoding, _type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "htmlSource", 
      "baseURI", 
      "encoding", 
      "_type"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._rfc822_date

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._rfc822_day

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._rfc822_dayname

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._rfc822_hour

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._rfc822_match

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

### helpers.feedparser._rfc822_month

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._rfc822_time

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._rfc822_tz

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._rfc822_year

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.feedparser._s2bytes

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._sanitizeHTML

- Kind: function
- Signature: (htmlSource, encoding, _type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "htmlSource", 
      "encoding", 
      "_type"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 2918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._splithost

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._splittype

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._splituser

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._stripDoctype

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._toUTF8

- Kind: function
- Signature: (data, encoding)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data", 
      "encoding"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3777, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._urljoin

- Kind: function
- Signature: (base, uri)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "base", 
      "uri"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser._xmlescape

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data", 
      "entities"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.dict>"
    ], 
    "filename": "scripts/common/Lib/xml/sax/saxutils.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.feedparser.build_opener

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

### helpers.feedparser.chardet

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### helpers.feedparser.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "filter(function or None, iterable) -> list, string or tuple\n\nReturn a sequence yielding those items of iterable for which function(item)\nis true. If function is None, return the items that are true.\nIf iterable is a string or a tuple, the result also has that type; otherwise\nit is always a list.", 
    "kind": "native_callable"
  }
}

### helpers.feedparser.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### helpers.feedparser.parse

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "url_file_stream_or_string", 
      "etag", 
      "modified", 
      "agent", 
      "referrer", 
      "handlers", 
      "request_headers", 
      "response_headers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser.registerDateHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/feedparser.py", 
    "first_line": 3152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser.unichr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unichr(i) -> Unicode character

Return a Unicode string of one character with ordinal i; 0 <= i <= 0x10ffff.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "unichr(i) -> Unicode character\n\nReturn a Unicode string of one character with ordinal i; 0 <= i <= 0x10ffff.", 
    "kind": "native_callable"
  }
}

### helpers.feedparser.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

### helpers.feedparser.urljoin

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "base", 
      "url", 
      "allow_fragments"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser.urlparse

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
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser.urlsplit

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

### helpers.feedparser.urlunparse

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.feedparser.urlunsplit

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/urlparse.py", 
    "first_line": 254, 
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

- helpers.feedparser.CharacterEncodingOverride — INHERITS → helpers.feedparser.ThingsNobodyCaresAboutButMe (Runtime class __bases__)
- helpers.feedparser.CharacterEncodingUnknown — INHERITS → helpers.feedparser.ThingsNobodyCaresAboutButMe (Runtime class __bases__)
- helpers.feedparser.EndBracketMatch — DECLARES_METHOD → helpers.feedparser.EndBracketMatch.start (Runtime class dictionary)
- helpers.feedparser.FeedParserDict — DECLARES_METHOD → helpers.feedparser.FeedParserDict.get (Runtime class dictionary)
- helpers.feedparser.FeedParserDict — DECLARES_METHOD → helpers.feedparser.FeedParserDict.has_key (Runtime class dictionary)
- helpers.feedparser.FeedParserDict — DECLARES_METHOD → helpers.feedparser.FeedParserDict.setdefault (Runtime class dictionary)
- helpers.feedparser.FeedParserDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- helpers.feedparser.HTTPDefaultErrorHandler — DECLARES_METHOD → helpers.feedparser.HTTPDefaultErrorHandler.http_error_default (Runtime class dictionary)
- helpers.feedparser.HTTPDefaultErrorHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- helpers.feedparser.HTTPDigestAuthHandler — DECLARES_METHOD → helpers.feedparser.HTTPDigestAuthHandler.http_error_401 (Runtime class dictionary)
- helpers.feedparser.HTTPDigestAuthHandler — INHERITS → urllib2.AbstractDigestAuthHandler (Runtime class __bases__)
- helpers.feedparser.HTTPDigestAuthHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- helpers.feedparser.HTTPRedirectHandler — DECLARES_METHOD → helpers.feedparser.HTTPRedirectHandler.http_error_301 (Runtime class dictionary)
- helpers.feedparser.HTTPRedirectHandler — DECLARES_METHOD → helpers.feedparser.HTTPRedirectHandler.http_error_302 (Runtime class dictionary)
- helpers.feedparser.HTTPRedirectHandler — DECLARES_METHOD → helpers.feedparser.HTTPRedirectHandler.http_error_303 (Runtime class dictionary)
- helpers.feedparser.HTTPRedirectHandler — DECLARES_METHOD → helpers.feedparser.HTTPRedirectHandler.http_error_307 (Runtime class dictionary)
- helpers.feedparser.HTTPRedirectHandler — DECLARES_METHOD → helpers.feedparser.HTTPRedirectHandler.redirect_request (Runtime class dictionary)
- helpers.feedparser.HTTPRedirectHandler — INHERITS → urllib2.BaseHandler (Runtime class __bases__)
- helpers.feedparser.NonXMLContentType — INHERITS → helpers.feedparser.ThingsNobodyCaresAboutButMe (Runtime class __bases__)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.add_data (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.add_header (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.add_unredirected_header (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.get_data (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.get_full_url (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.get_header (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.get_host (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.get_method (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.get_origin_req_host (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.get_selector (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.get_type (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.has_data (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.has_header (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.has_proxy (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.header_items (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.is_unverifiable (Runtime class dictionary)
- helpers.feedparser.Request — DECLARES_METHOD → helpers.feedparser.Request.set_proxy (Runtime class dictionary)
- helpers.feedparser.ThingsNobodyCaresAboutButMe — INHERITS → exceptions.Exception (Runtime class __bases__)
- helpers.feedparser.UndeclaredNamespace — INHERITS → exceptions.Exception (Runtime class __bases__)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor._BaseHTMLProcessor__parse_starttag (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor._new_declname_match (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor._scan_name (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor._shorttag_replace (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.convert_charref (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.convert_entityref (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.feed (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.goahead (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.handle_charref (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.handle_comment (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.handle_data (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.handle_decl (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.handle_entityref (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.handle_pi (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.normalize_attrs (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.output (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.parse_declaration (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.parse_starttag (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.reset (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.unknown_endtag (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — DECLARES_METHOD → helpers.feedparser._BaseHTMLProcessor.unknown_starttag (Runtime class dictionary)
- helpers.feedparser._BaseHTMLProcessor — INHERITS → sgmllib.SGMLParser (Runtime class __bases__)
- helpers.feedparser._EndBracketRegEx — DECLARES_METHOD → helpers.feedparser._EndBracketRegEx.search (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._addTag (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._addXFN (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._cdf_common (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_abstract (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_author (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_body (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_category (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_channel (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_content (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_content_encoded (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_contributor (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_copyright (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_created (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_creativeCommons_license (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_creativecommons_license (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_dc_author (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_dc_contributor (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_dc_creator (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_dc_date (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_dc_description (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_dc_language (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_dc_publisher (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_dc_rights (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_dc_subject (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_dc_title (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_dcterms_created (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_dcterms_issued (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_dcterms_modified (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_description (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_email (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_entry (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_expirationdate (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_feed (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_feedburner_browserfriendly (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_fullitem (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_generator (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_guid (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_height (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_homepage (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_id (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_image (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_info (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_issued (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_item (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_itunes_author (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_itunes_block (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_itunes_category (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_itunes_email (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_itunes_explicit (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_itunes_keywords (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_itunes_name (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_itunes_owner (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_itunes_subtitle (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_itunes_summary (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_keywords (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_language (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_lastbuilddate (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_link (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_managingeditor (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_media_category (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_media_player (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_media_thumbnail (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_media_title (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_modified (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_name (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_newlocation (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_pubdate (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_published (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_rights (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_source (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_subtitle (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_summary (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_tagline (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_textInput (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_textinput (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_title (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_updated (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_uri (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_url (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_webmaster (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_width (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._end_xhtml_body (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._getAttribute (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._getContext (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._isBase64 (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._itsAnHrefDamnIt (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._mapToStandardPrefix (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._normalize_attributes (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._save (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._save_author (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._save_contributor (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_abstract (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_admin_errorreportsto (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_admin_generatoragent (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_author (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_body (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_category (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_cc_license (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_channel (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_cloud (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_content (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_content_encoded (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_contributor (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_copyright (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_created (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_creativeCommons_license (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_creativecommons_license (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_dc_author (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_dc_contributor (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_dc_creator (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_dc_date (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_dc_description (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_dc_language (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_dc_publisher (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_dc_rights (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_dc_subject (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_dc_title (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_dcterms_created (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_dcterms_issued (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_dcterms_modified (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_description (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_email (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_enclosure (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_entry (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_expirationdate (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_feed (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_feedburner_browserfriendly (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_fullitem (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_generator (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_guid (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_height (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_homepage (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_id (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_image (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_info (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_issued (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_item (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_itunes_author (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_itunes_category (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_itunes_email (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_itunes_image (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_itunes_link (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_itunes_name (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_itunes_owner (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_itunes_subtitle (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_itunes_summary (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_keywords (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_language (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_lastbuilddate (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_link (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_managingeditor (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_media_category (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_media_content (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_media_player (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_media_thumbnail (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_media_title (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_modified (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_name (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_newlocation (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_pubdate (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_published (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_rights (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_rss (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_source (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_subtitle (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_summary (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_tagline (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_textInput (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_textinput (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_title (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_updated (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_uri (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_url (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_webmaster (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_width (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._start_xhtml_body (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin._sync_author_detail (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.decodeEntities (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.handle_charref (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.handle_comment (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.handle_data (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.handle_decl (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.handle_entityref (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.handle_pi (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.lookslikehtml (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.mapContentType (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.parse_declaration (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.pop (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.popContent (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.push (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.pushContent (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.resolveURI (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.strattrs (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.trackNamespace (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.unknown_endtag (Runtime class dictionary)
- helpers.feedparser._FeedParserMixin — DECLARES_METHOD → helpers.feedparser._FeedParserMixin.unknown_starttag (Runtime class dictionary)
- helpers.feedparser._FeedURLHandler — DECLARES_METHOD → helpers.feedparser._FeedURLHandler.http_error_300 (Runtime class dictionary)
- helpers.feedparser._FeedURLHandler — DECLARES_METHOD → helpers.feedparser._FeedURLHandler.http_error_301 (Runtime class dictionary)
- helpers.feedparser._FeedURLHandler — DECLARES_METHOD → helpers.feedparser._FeedURLHandler.http_error_302 (Runtime class dictionary)
- helpers.feedparser._FeedURLHandler — DECLARES_METHOD → helpers.feedparser._FeedURLHandler.http_error_303 (Runtime class dictionary)
- helpers.feedparser._FeedURLHandler — DECLARES_METHOD → helpers.feedparser._FeedURLHandler.http_error_307 (Runtime class dictionary)
- helpers.feedparser._FeedURLHandler — DECLARES_METHOD → helpers.feedparser._FeedURLHandler.http_error_401 (Runtime class dictionary)
- helpers.feedparser._FeedURLHandler — DECLARES_METHOD → helpers.feedparser._FeedURLHandler.http_error_default (Runtime class dictionary)
- helpers.feedparser._FeedURLHandler — INHERITS → urllib2.HTTPDefaultErrorHandler (Runtime class __bases__)
- helpers.feedparser._FeedURLHandler — INHERITS → urllib2.HTTPDigestAuthHandler (Runtime class __bases__)
- helpers.feedparser._FeedURLHandler — INHERITS → urllib2.HTTPRedirectHandler (Runtime class __bases__)
- helpers.feedparser._HTMLSanitizer — DECLARES_METHOD → helpers.feedparser._HTMLSanitizer.handle_data (Runtime class dictionary)
- helpers.feedparser._HTMLSanitizer — DECLARES_METHOD → helpers.feedparser._HTMLSanitizer.handle_decl (Runtime class dictionary)
- helpers.feedparser._HTMLSanitizer — DECLARES_METHOD → helpers.feedparser._HTMLSanitizer.handle_pi (Runtime class dictionary)
- helpers.feedparser._HTMLSanitizer — DECLARES_METHOD → helpers.feedparser._HTMLSanitizer.parse_comment (Runtime class dictionary)
- helpers.feedparser._HTMLSanitizer — DECLARES_METHOD → helpers.feedparser._HTMLSanitizer.reset (Runtime class dictionary)
- helpers.feedparser._HTMLSanitizer — DECLARES_METHOD → helpers.feedparser._HTMLSanitizer.sanitize_style (Runtime class dictionary)
- helpers.feedparser._HTMLSanitizer — DECLARES_METHOD → helpers.feedparser._HTMLSanitizer.unknown_endtag (Runtime class dictionary)
- helpers.feedparser._HTMLSanitizer — DECLARES_METHOD → helpers.feedparser._HTMLSanitizer.unknown_starttag (Runtime class dictionary)
- helpers.feedparser._HTMLSanitizer — INHERITS → helpers.feedparser._BaseHTMLProcessor (Runtime class __bases__)
- helpers.feedparser._LooseFeedParser — DECLARES_METHOD → helpers.feedparser._LooseFeedParser.decodeEntities (Runtime class dictionary)
- helpers.feedparser._LooseFeedParser — DECLARES_METHOD → helpers.feedparser._LooseFeedParser.strattrs (Runtime class dictionary)
- helpers.feedparser._LooseFeedParser — INHERITS → helpers.feedparser._BaseHTMLProcessor (Runtime class __bases__)
- helpers.feedparser._LooseFeedParser — INHERITS → helpers.feedparser._FeedParserMixin (Runtime class __bases__)
- helpers.feedparser._MicroformatsParser — DECLARES_METHOD → helpers.feedparser._MicroformatsParser.findEnclosures (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser — DECLARES_METHOD → helpers.feedparser._MicroformatsParser.findTags (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser — DECLARES_METHOD → helpers.feedparser._MicroformatsParser.findVCards (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser — DECLARES_METHOD → helpers.feedparser._MicroformatsParser.findXFN (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser — DECLARES_METHOD → helpers.feedparser._MicroformatsParser.getPropertyValue (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser — DECLARES_METHOD → helpers.feedparser._MicroformatsParser.isProbablyDownloadable (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser — DECLARES_METHOD → helpers.feedparser._MicroformatsParser.normalize (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser — DECLARES_METHOD → helpers.feedparser._MicroformatsParser.toISO8601 (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser — DECLARES_METHOD → helpers.feedparser._MicroformatsParser.unique (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser — DECLARES_METHOD → helpers.feedparser._MicroformatsParser.vcardEscape (Runtime class dictionary)
- helpers.feedparser._MicroformatsParser — DECLARES_METHOD → helpers.feedparser._MicroformatsParser.vcardFold (Runtime class dictionary)
- helpers.feedparser._RelativeURIResolver — DECLARES_METHOD → helpers.feedparser._RelativeURIResolver.resolveURI (Runtime class dictionary)
- helpers.feedparser._RelativeURIResolver — DECLARES_METHOD → helpers.feedparser._RelativeURIResolver.unknown_starttag (Runtime class dictionary)
- helpers.feedparser._RelativeURIResolver — INHERITS → helpers.feedparser._BaseHTMLProcessor (Runtime class __bases__)
- helpers.feedparser._StrictFeedParser — DECLARES_METHOD → helpers.feedparser._StrictFeedParser.characters (Runtime class dictionary)
- helpers.feedparser._StrictFeedParser — DECLARES_METHOD → helpers.feedparser._StrictFeedParser.endElementNS (Runtime class dictionary)
- helpers.feedparser._StrictFeedParser — DECLARES_METHOD → helpers.feedparser._StrictFeedParser.error (Runtime class dictionary)
- helpers.feedparser._StrictFeedParser — DECLARES_METHOD → helpers.feedparser._StrictFeedParser.fatalError (Runtime class dictionary)
- helpers.feedparser._StrictFeedParser — DECLARES_METHOD → helpers.feedparser._StrictFeedParser.startElementNS (Runtime class dictionary)
- helpers.feedparser._StrictFeedParser — DECLARES_METHOD → helpers.feedparser._StrictFeedParser.startPrefixMapping (Runtime class dictionary)
- helpers.feedparser._StrictFeedParser — DECLARES_METHOD → helpers.feedparser._StrictFeedParser.warning (Runtime class dictionary)
- helpers.feedparser._StrictFeedParser — INHERITS → helpers.feedparser._FeedParserMixin (Runtime class __bases__)
- helpers.feedparser._StrictFeedParser — INHERITS → xml.sax.handler.ContentHandler (Runtime class __bases__)
- helpers.feedparser._StringIO — INHERITS → _io._BufferedIOBase (Runtime class __bases__)
- helpers.feedparser.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.feedparser.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- helpers.feedparser — IMPORTS → base64 (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → binascii (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → cgi (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → codecs (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → copy (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → datetime (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → gzip (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → py2to3.compat.base64compat (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → re (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → rfc822 (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → sgmllib (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → string (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → struct (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → time (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → warnings (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → xml (Runtime module namespace reference)
- helpers.feedparser — IMPORTS → zlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:27Z | runtime_introspection | Read-only REPL inventory: 368 symbols and 323 relationships.
