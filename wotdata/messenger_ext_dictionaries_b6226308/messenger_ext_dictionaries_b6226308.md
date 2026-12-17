# messenger.ext.dictionaries runtime API

- Module: messenger.ext.dictionaries
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:04:57Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### messenger.ext.dictionaries

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BasicOLDictionary", 
    "ChinaOLDictionary", 
    "DomainNameDictionary", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "ObsceneLanguageDictionary", 
    "ResMgr", 
    "SpecialOLDictionary", 
    "_defaultReplacementFunction", 
    "absolute_import", 
    "html", 
    "re", 
    "sre_compile", 
    "unicode", 
    "viewitems"
  ]
}

### messenger.ext.dictionaries.BasicOLDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BasicOLDictionary__badWordPatterns", 
    "_BasicOLDictionary__equivalents", 
    "_BasicOLDictionary__nonAlphaNumPattern", 
    "load", 
    "searchAndReplace"
  ], 
  "bases": [
    "messenger.ext.dictionaries.ObsceneLanguageDictionary"
  ]
}

### messenger.ext.dictionaries.BasicOLDictionary.load

- Kind: method
- Signature: (cls, resourceId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.dictionaries.BasicOLDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "resourceId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.BasicOLDictionary.searchAndReplace

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.dictionaries.BasicOLDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.ChinaOLDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ChinaOLDictionary__badWordPatterns", 
    "_ChinaOLDictionary__equivalents", 
    "load", 
    "searchAndReplace"
  ], 
  "bases": [
    "messenger.ext.dictionaries.SpecialOLDictionary"
  ]
}

### messenger.ext.dictionaries.ChinaOLDictionary.load

- Kind: method
- Signature: (cls, resourceId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.dictionaries.ChinaOLDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "resourceId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.ChinaOLDictionary.searchAndReplace

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.dictionaries.ChinaOLDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.DomainNameDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_DomainNameDictionary__domainNamePatterns", 
    "_DomainNameDictionary__webPrefix", 
    "load", 
    "overrideReplacementFunction", 
    "replace", 
    "resetReplacementFunction", 
    "searchAndReplace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.ext.dictionaries.DomainNameDictionary.load

- Kind: method
- Signature: (cls, resourceId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.dictionaries.DomainNameDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "resourceId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.DomainNameDictionary.overrideReplacementFunction

- Kind: method
- Signature: (function)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.dictionaries.DomainNameDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "function"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.DomainNameDictionary.replace

- Kind: method
- Signature: (word)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.dictionaries.DomainNameDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "word"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.DomainNameDictionary.resetReplacementFunction

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.dictionaries.DomainNameDictionary", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.DomainNameDictionary.searchAndReplace

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.dictionaries.DomainNameDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.LOG_ERROR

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

### messenger.ext.dictionaries.ObsceneLanguageDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "overrideReplacementFunction", 
    "replace", 
    "resetReplacementFunction", 
    "searchAndReplace"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.ext.dictionaries.ObsceneLanguageDictionary.overrideReplacementFunction

- Kind: method
- Signature: (function)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.dictionaries.ObsceneLanguageDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "function"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.ObsceneLanguageDictionary.replace

- Kind: method
- Signature: (word)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.dictionaries.ObsceneLanguageDictionary", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "word"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.ObsceneLanguageDictionary.resetReplacementFunction

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.dictionaries.ObsceneLanguageDictionary", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.ObsceneLanguageDictionary.searchAndReplace

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.dictionaries.ObsceneLanguageDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.SpecialOLDictionary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_SpecialOLDictionary__badWordPatterns", 
    "load", 
    "searchAndReplace"
  ], 
  "bases": [
    "messenger.ext.dictionaries.ObsceneLanguageDictionary"
  ]
}

### messenger.ext.dictionaries.SpecialOLDictionary.load

- Kind: method
- Signature: (cls, resourceId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.dictionaries.SpecialOLDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "resourceId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.SpecialOLDictionary.searchAndReplace

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.ext.dictionaries.SpecialOLDictionary", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries._defaultReplacementFunction

- Kind: function
- Signature: (word)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "word"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/ext/dictionaries.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.ext.dictionaries.unicode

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

### messenger.ext.dictionaries.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- messenger.ext.dictionaries.BasicOLDictionary — DECLARES_METHOD → messenger.ext.dictionaries.BasicOLDictionary.load (Runtime class dictionary)
- messenger.ext.dictionaries.BasicOLDictionary — DECLARES_METHOD → messenger.ext.dictionaries.BasicOLDictionary.searchAndReplace (Runtime class dictionary)
- messenger.ext.dictionaries.BasicOLDictionary — INHERITS → messenger.ext.dictionaries.ObsceneLanguageDictionary (Runtime class __bases__)
- messenger.ext.dictionaries.ChinaOLDictionary — DECLARES_METHOD → messenger.ext.dictionaries.ChinaOLDictionary.load (Runtime class dictionary)
- messenger.ext.dictionaries.ChinaOLDictionary — DECLARES_METHOD → messenger.ext.dictionaries.ChinaOLDictionary.searchAndReplace (Runtime class dictionary)
- messenger.ext.dictionaries.ChinaOLDictionary — INHERITS → messenger.ext.dictionaries.SpecialOLDictionary (Runtime class __bases__)
- messenger.ext.dictionaries.DomainNameDictionary — DECLARES_METHOD → messenger.ext.dictionaries.DomainNameDictionary.load (Runtime class dictionary)
- messenger.ext.dictionaries.DomainNameDictionary — DECLARES_METHOD → messenger.ext.dictionaries.DomainNameDictionary.overrideReplacementFunction (Runtime class dictionary)
- messenger.ext.dictionaries.DomainNameDictionary — DECLARES_METHOD → messenger.ext.dictionaries.DomainNameDictionary.replace (Runtime class dictionary)
- messenger.ext.dictionaries.DomainNameDictionary — DECLARES_METHOD → messenger.ext.dictionaries.DomainNameDictionary.resetReplacementFunction (Runtime class dictionary)
- messenger.ext.dictionaries.DomainNameDictionary — DECLARES_METHOD → messenger.ext.dictionaries.DomainNameDictionary.searchAndReplace (Runtime class dictionary)
- messenger.ext.dictionaries.DomainNameDictionary — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.ext.dictionaries.ObsceneLanguageDictionary — DECLARES_METHOD → messenger.ext.dictionaries.ObsceneLanguageDictionary.overrideReplacementFunction (Runtime class dictionary)
- messenger.ext.dictionaries.ObsceneLanguageDictionary — DECLARES_METHOD → messenger.ext.dictionaries.ObsceneLanguageDictionary.replace (Runtime class dictionary)
- messenger.ext.dictionaries.ObsceneLanguageDictionary — DECLARES_METHOD → messenger.ext.dictionaries.ObsceneLanguageDictionary.resetReplacementFunction (Runtime class dictionary)
- messenger.ext.dictionaries.ObsceneLanguageDictionary — DECLARES_METHOD → messenger.ext.dictionaries.ObsceneLanguageDictionary.searchAndReplace (Runtime class dictionary)
- messenger.ext.dictionaries.ObsceneLanguageDictionary — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.ext.dictionaries.SpecialOLDictionary — DECLARES_METHOD → messenger.ext.dictionaries.SpecialOLDictionary.load (Runtime class dictionary)
- messenger.ext.dictionaries.SpecialOLDictionary — DECLARES_METHOD → messenger.ext.dictionaries.SpecialOLDictionary.searchAndReplace (Runtime class dictionary)
- messenger.ext.dictionaries.SpecialOLDictionary — INHERITS → messenger.ext.dictionaries.ObsceneLanguageDictionary (Runtime class __bases__)
- messenger.ext.dictionaries.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- messenger.ext.dictionaries — IMPORTS → ResMgr (Runtime module namespace reference)
- messenger.ext.dictionaries — IMPORTS → helpers.html (Runtime module namespace reference)
- messenger.ext.dictionaries — IMPORTS → re (Runtime module namespace reference)
- messenger.ext.dictionaries — IMPORTS → sre_compile (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:04:57Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
