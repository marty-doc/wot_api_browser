# cgi runtime API

- Module: cgi
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:20Z
- Symbols: 60
- Resources: 0

## Runtime symbols

### cgi

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "FieldStorage", 
    "FormContent", 
    "FormContentDict", 
    "InterpFormContentDict", 
    "MiniFieldStorage", 
    "StringIO", 
    "SvFormContentDict", 
    "UserDict", 
    "_parseparam", 
    "attrgetter", 
    "catch_warnings", 
    "dolog", 
    "escape", 
    "filterwarnings", 
    "initlog", 
    "log", 
    "logfile", 
    "logfp", 
    "maxlen", 
    "mimetools", 
    "nolog", 
    "os", 
    "parse", 
    "parse_header", 
    "parse_multipart", 
    "parse_qs", 
    "parse_qsl", 
    "print_arguments", 
    "print_directory", 
    "print_environ", 
    "print_environ_usage", 
    "print_exception", 
    "print_form", 
    "rfc822", 
    "sys", 
    "test", 
    "urlparse", 
    "valid_boundary", 
    "warn"
  ]
}

### cgi.FieldStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "FieldStorageClass", 
    "_FieldStorage__write", 
    "bufsize", 
    "getfirst", 
    "getlist", 
    "getvalue", 
    "has_key", 
    "keys", 
    "make_file", 
    "read_binary", 
    "read_lines", 
    "read_lines_to_eof", 
    "read_lines_to_outerboundary", 
    "read_multi", 
    "read_single", 
    "read_urlencoded", 
    "skip_lines"
  ], 
  "bases": []
}

### cgi.FieldStorage._FieldStorage__write

- Kind: method
- Signature: (self, line)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FieldStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "line"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FieldStorage.getfirst

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FieldStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FieldStorage.getlist

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FieldStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FieldStorage.getvalue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FieldStorage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FieldStorage.has_key

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FieldStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FieldStorage.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FieldStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FieldStorage.make_file

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FieldStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "binary"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FieldStorage.read_binary

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FieldStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FieldStorage.read_lines

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FieldStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FieldStorage.read_lines_to_eof

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FieldStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FieldStorage.read_lines_to_outerboundary

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FieldStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FieldStorage.read_multi

- Kind: method
- Signature: (self, environ, keep_blank_values, strict_parsing)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FieldStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "environ", 
      "keep_blank_values", 
      "strict_parsing"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FieldStorage.read_single

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FieldStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FieldStorage.read_urlencoded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FieldStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FieldStorage.skip_lines

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FieldStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FormContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "indexed_value", 
    "length", 
    "pars", 
    "stripped", 
    "value", 
    "values"
  ], 
  "bases": [
    "cgi.FormContentDict"
  ]
}

### cgi.FormContent.indexed_value

- Kind: method
- Signature: (self, key, location)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FormContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "location"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FormContent.length

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FormContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FormContent.pars

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FormContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 908, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FormContent.stripped

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FormContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FormContent.value

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FormContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FormContent.values

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.FormContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.FormContentDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "UserDict.UserDict"
  ]
}

### cgi.InterpFormContentDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "items", 
    "values"
  ], 
  "bases": [
    "cgi.SvFormContentDict"
  ]
}

### cgi.InterpFormContentDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.InterpFormContentDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.InterpFormContentDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.InterpFormContentDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.MiniFieldStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "disposition", 
    "disposition_options", 
    "file", 
    "filename", 
    "headers", 
    "list", 
    "type", 
    "type_options"
  ], 
  "bases": []
}

### cgi.StringIO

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

### cgi.SvFormContentDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getlist", 
    "items", 
    "values"
  ], 
  "bases": [
    "cgi.FormContentDict"
  ]
}

### cgi.SvFormContentDict.getlist

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.SvFormContentDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.SvFormContentDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.SvFormContentDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 852, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.SvFormContentDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgi.SvFormContentDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi._parseparam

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
    "code_flags": 99, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.attrgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

attrgetter(attr, ...) --> attrgetter object

Return a callable object that fetches the given attribute(s) from its operand.
After f = attrgetter('name'), the call f(r) returns r.name.
After g = attrgetter('name', 'date'), the call g(r) returns (r.name, r.date).
After h = attrgetter('name.first', 'name.last'), the call h(r) returns
(r.name.first, r.name.last).

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgi.catch_warnings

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

### cgi.dolog

- Kind: function
- Signature: (fmt, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fmt"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### cgi.escape

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "quote"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.filterwarnings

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

### cgi.initlog

- Kind: function
- Signature: (*allargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### cgi.log

- Kind: function
- Signature: (*allargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### cgi.logfile

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### cgi.logfp

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### cgi.maxlen

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### cgi.nolog

- Kind: function
- Signature: (*allargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### cgi.parse

- Kind: function
- Signature: (fp=, environ={'TMP': 'C:\\Users\\User\\AppData\\Local\\Temp', 'USERNAME': 'User', 'COMPUTERNA, keep_blank_values=0, strict_parsing=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "fp", 
      "environ", 
      "keep_blank_values", 
      "strict_parsing"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.instance>", 
      "0", 
      "0"
    ], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.parse_header

- Kind: function
- Signature: (line)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "line"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.parse_multipart

- Kind: function
- Signature: (fp, pdict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fp", 
      "pdict"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.parse_qs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "qs", 
      "keep_blank_values", 
      "strict_parsing"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.parse_qsl

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "qs", 
      "keep_blank_values", 
      "strict_parsing", 
      "max_num_fields"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0", 
      ""
    ], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.print_arguments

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
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.print_directory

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
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.print_environ

- Kind: function
- Signature: (environ={'TMP': 'C:\\Users\\User\\AppData\\Local\\Temp', 'USERNAME': 'User', 'COMPUTERNA)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "environ"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.instance>"
    ], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.print_environ_usage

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
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 1016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.print_exception

- Kind: function
- Signature: (type=, value=, tb=, limit=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "type", 
      "value", 
      "tb", 
      "limit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.print_form

- Kind: function
- Signature: (form)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "form"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.test

- Kind: function
- Signature: (environ={'TMP': 'C:\\Users\\User\\AppData\\Local\\Temp', 'USERNAME': 'User', 'COMPUTERNA)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "environ"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.instance>"
    ], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.valid_boundary

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "_vb_pattern"
    ], 
    "code_flags": 67, 
    "defaults": [
      "^[ -~]{0,200}[!-~]$"
    ], 
    "filename": "scripts/common/Lib/cgi.py", 
    "first_line": 1074, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgi.warn

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Issue a warning, or maybe ignore it or raise an exception.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "Issue a warning, or maybe ignore it or raise an exception.", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgi.FieldStorage — DECLARES_METHOD → cgi.FieldStorage._FieldStorage__write (Runtime class dictionary)
- cgi.FieldStorage — DECLARES_METHOD → cgi.FieldStorage.getfirst (Runtime class dictionary)
- cgi.FieldStorage — DECLARES_METHOD → cgi.FieldStorage.getlist (Runtime class dictionary)
- cgi.FieldStorage — DECLARES_METHOD → cgi.FieldStorage.getvalue (Runtime class dictionary)
- cgi.FieldStorage — DECLARES_METHOD → cgi.FieldStorage.has_key (Runtime class dictionary)
- cgi.FieldStorage — DECLARES_METHOD → cgi.FieldStorage.keys (Runtime class dictionary)
- cgi.FieldStorage — DECLARES_METHOD → cgi.FieldStorage.make_file (Runtime class dictionary)
- cgi.FieldStorage — DECLARES_METHOD → cgi.FieldStorage.read_binary (Runtime class dictionary)
- cgi.FieldStorage — DECLARES_METHOD → cgi.FieldStorage.read_lines (Runtime class dictionary)
- cgi.FieldStorage — DECLARES_METHOD → cgi.FieldStorage.read_lines_to_eof (Runtime class dictionary)
- cgi.FieldStorage — DECLARES_METHOD → cgi.FieldStorage.read_lines_to_outerboundary (Runtime class dictionary)
- cgi.FieldStorage — DECLARES_METHOD → cgi.FieldStorage.read_multi (Runtime class dictionary)
- cgi.FieldStorage — DECLARES_METHOD → cgi.FieldStorage.read_single (Runtime class dictionary)
- cgi.FieldStorage — DECLARES_METHOD → cgi.FieldStorage.read_urlencoded (Runtime class dictionary)
- cgi.FieldStorage — DECLARES_METHOD → cgi.FieldStorage.skip_lines (Runtime class dictionary)
- cgi.FormContentDict — INHERITS → UserDict.UserDict (Runtime class __bases__)
- cgi.FormContent — DECLARES_METHOD → cgi.FormContent.indexed_value (Runtime class dictionary)
- cgi.FormContent — DECLARES_METHOD → cgi.FormContent.length (Runtime class dictionary)
- cgi.FormContent — DECLARES_METHOD → cgi.FormContent.pars (Runtime class dictionary)
- cgi.FormContent — DECLARES_METHOD → cgi.FormContent.stripped (Runtime class dictionary)
- cgi.FormContent — DECLARES_METHOD → cgi.FormContent.value (Runtime class dictionary)
- cgi.FormContent — DECLARES_METHOD → cgi.FormContent.values (Runtime class dictionary)
- cgi.FormContent — INHERITS → cgi.FormContentDict (Runtime class __bases__)
- cgi.InterpFormContentDict — DECLARES_METHOD → cgi.InterpFormContentDict.items (Runtime class dictionary)
- cgi.InterpFormContentDict — DECLARES_METHOD → cgi.InterpFormContentDict.values (Runtime class dictionary)
- cgi.InterpFormContentDict — INHERITS → cgi.SvFormContentDict (Runtime class __bases__)
- cgi.SvFormContentDict — DECLARES_METHOD → cgi.SvFormContentDict.getlist (Runtime class dictionary)
- cgi.SvFormContentDict — DECLARES_METHOD → cgi.SvFormContentDict.items (Runtime class dictionary)
- cgi.SvFormContentDict — DECLARES_METHOD → cgi.SvFormContentDict.values (Runtime class dictionary)
- cgi.SvFormContentDict — INHERITS → cgi.FormContentDict (Runtime class __bases__)
- cgi.attrgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- cgi.catch_warnings — INHERITS → __builtin__.object (Runtime class __bases__)
- cgi — IMPORTS → UserDict (Runtime module namespace reference)
- cgi — IMPORTS → mimetools (Runtime module namespace reference)
- cgi — IMPORTS → os (Runtime module namespace reference)
- cgi — IMPORTS → rfc822 (Runtime module namespace reference)
- cgi — IMPORTS → sys (Runtime module namespace reference)
- cgi — IMPORTS → urlparse (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:20Z | runtime_introspection | Read-only REPL inventory: 60 symbols and 38 relationships.
