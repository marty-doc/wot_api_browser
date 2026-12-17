# textwrap runtime API

- Module: textwrap
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:37Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### textwrap

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "TextWrapper", 
    "_leading_whitespace_re", 
    "_unicode", 
    "_whitespace", 
    "_whitespace_only_re", 
    "dedent", 
    "fill", 
    "re", 
    "string", 
    "wrap"
  ]
}

### textwrap.TextWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_fix_sentence_endings", 
    "_handle_long_word", 
    "_munge_whitespace", 
    "_split", 
    "_wrap_chunks", 
    "fill", 
    "sentence_end_re", 
    "unicode_whitespace_trans", 
    "uspace", 
    "whitespace_trans", 
    "wordsep_re", 
    "wordsep_simple_re", 
    "wrap", 
    "x"
  ], 
  "bases": []
}

### textwrap.TextWrapper._fix_sentence_endings

- Kind: method
- Signature: (self, chunks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "textwrap.TextWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chunks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/textwrap.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### textwrap.TextWrapper._handle_long_word

- Kind: method
- Signature: (self, reversed_chunks, cur_line, cur_len, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "textwrap.TextWrapper", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "reversed_chunks", 
      "cur_line", 
      "cur_len", 
      "width"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/textwrap.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### textwrap.TextWrapper._munge_whitespace

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "textwrap.TextWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/textwrap.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### textwrap.TextWrapper._split

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "textwrap.TextWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/textwrap.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### textwrap.TextWrapper._wrap_chunks

- Kind: method
- Signature: (self, chunks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "textwrap.TextWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chunks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/textwrap.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### textwrap.TextWrapper.fill

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "textwrap.TextWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/textwrap.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### textwrap.TextWrapper.wrap

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "textwrap.TextWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/textwrap.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### textwrap._unicode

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

### textwrap._whitespace

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### textwrap.dedent

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/textwrap.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### textwrap.fill

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "text", 
      "width"
    ], 
    "code_flags": 75, 
    "defaults": [
      "70"
    ], 
    "filename": "scripts/common/Lib/textwrap.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### textwrap.wrap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "text", 
      "width"
    ], 
    "code_flags": 75, 
    "defaults": [
      "70"
    ], 
    "filename": "scripts/common/Lib/textwrap.py", 
    "first_line": 343, 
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

- textwrap.TextWrapper — DECLARES_METHOD → textwrap.TextWrapper._fix_sentence_endings (Runtime class dictionary)
- textwrap.TextWrapper — DECLARES_METHOD → textwrap.TextWrapper._handle_long_word (Runtime class dictionary)
- textwrap.TextWrapper — DECLARES_METHOD → textwrap.TextWrapper._munge_whitespace (Runtime class dictionary)
- textwrap.TextWrapper — DECLARES_METHOD → textwrap.TextWrapper._split (Runtime class dictionary)
- textwrap.TextWrapper — DECLARES_METHOD → textwrap.TextWrapper._wrap_chunks (Runtime class dictionary)
- textwrap.TextWrapper — DECLARES_METHOD → textwrap.TextWrapper.fill (Runtime class dictionary)
- textwrap.TextWrapper — DECLARES_METHOD → textwrap.TextWrapper.wrap (Runtime class dictionary)
- textwrap._unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- textwrap — IMPORTS → re (Runtime module namespace reference)
- textwrap — IMPORTS → string (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:37Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 10 relationships.
