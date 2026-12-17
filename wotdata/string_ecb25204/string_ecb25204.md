# string runtime API

- Module: string
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:32Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### string

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "Formatter", 
    "Template", 
    "_TemplateMetaclass", 
    "_float", 
    "_idmap", 
    "_idmapL", 
    "_int", 
    "_long", 
    "_multimap", 
    "_re", 
    "ascii_letters", 
    "ascii_lowercase", 
    "ascii_uppercase", 
    "atof", 
    "atof_error", 
    "atoi", 
    "atoi_error", 
    "atol", 
    "atol_error", 
    "capitalize", 
    "capwords", 
    "center", 
    "count", 
    "digits", 
    "expandtabs", 
    "find", 
    "hexdigits", 
    "index", 
    "index_error", 
    "join", 
    "joinfields", 
    "letters", 
    "ljust", 
    "lower", 
    "lowercase", 
    "lstrip", 
    "maketrans", 
    "octdigits", 
    "printable", 
    "punctuation", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitfields", 
    "strip", 
    "swapcase", 
    "translate", 
    "upper", 
    "uppercase", 
    "whitespace", 
    "zfill"
  ]
}

### string.Formatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_vformat", 
    "check_unused_args", 
    "convert_field", 
    "format", 
    "format_field", 
    "get_field", 
    "get_value", 
    "parse", 
    "vformat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### string.Formatter._vformat

- Kind: method
- Signature: (self, format_string, args, kwargs, used_args, recursion_depth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "string.Formatter", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "format_string", 
      "args", 
      "kwargs", 
      "used_args", 
      "recursion_depth"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.Formatter.check_unused_args

- Kind: method
- Signature: (self, used_args, args, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "string.Formatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "used_args", 
      "args", 
      "kwargs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.Formatter.convert_field

- Kind: method
- Signature: (self, value, conversion)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "string.Formatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "conversion"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 616, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.Formatter.format

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "string.Formatter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### string.Formatter.format_field

- Kind: method
- Signature: (self, value, format_spec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "string.Formatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "format_spec"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.Formatter.get_field

- Kind: method
- Signature: (self, field_name, args, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "string.Formatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "field_name", 
      "args", 
      "kwargs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.Formatter.get_value

- Kind: method
- Signature: (self, key, args, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "string.Formatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "key", 
      "args", 
      "kwargs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.Formatter.parse

- Kind: method
- Signature: (self, format_string)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "string.Formatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "format_string"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.Formatter.vformat

- Kind: method
- Signature: (self, format_string, args, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "string.Formatter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "format_string", 
      "args", 
      "kwargs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.Template

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_invalid", 
    "delimiter", 
    "idpattern", 
    "pattern", 
    "safe_substitute", 
    "substitute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### string.Template._invalid

- Kind: method
- Signature: (self, mo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "string.Template", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.Template.safe_substitute

- Kind: method
- Signature: (*args, **kws)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "string.Template", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 15, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### string.Template.substitute

- Kind: method
- Signature: (*args, **kws)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "string.Template", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 15, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### string._TemplateMetaclass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "pattern"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

### string._float

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

float(x) -> floating point number

Convert a string or number to a floating point number, if possible.

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_integer_ratio", 
    "conjugate", 
    "fromhex", 
    "hex", 
    "imag", 
    "is_integer", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### string._idmap

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### string._idmapL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### string._int

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### string._long

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### string._multimap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": []
}

### string.ascii_letters

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### string.ascii_lowercase

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### string.ascii_uppercase

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### string.atof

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
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.atof_error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Inappropriate argument value (of correct type).

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### string.atoi

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "base"
    ], 
    "code_flags": 67, 
    "defaults": [
      "10"
    ], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.atoi_error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Inappropriate argument value (of correct type).

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### string.atol

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "base"
    ], 
    "code_flags": 67, 
    "defaults": [
      "10"
    ], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.atol_error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Inappropriate argument value (of correct type).

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### string.capitalize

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
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.capwords

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "sep"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.center

- Kind: function
- Signature: (s, width, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "width"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### string.count

- Kind: function
- Signature: (s, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### string.digits

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### string.expandtabs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "tabsize"
    ], 
    "code_flags": 67, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.find

- Kind: function
- Signature: (s, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### string.hexdigits

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### string.index

- Kind: function
- Signature: (s, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### string.index_error

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Inappropriate argument value (of correct type).

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.StandardError"
  ]
}

### string.join

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "words", 
      "sep"
    ], 
    "code_flags": 67, 
    "defaults": [
      " "
    ], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.joinfields

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "words", 
      "sep"
    ], 
    "code_flags": 67, 
    "defaults": [
      " "
    ], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.letters

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### string.ljust

- Kind: function
- Signature: (s, width, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "width"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### string.lower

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
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.lowercase

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### string.lstrip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "chars"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.maketrans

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

### string.octdigits

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### string.printable

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### string.punctuation

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### string.replace

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "s", 
      "old", 
      "new", 
      "maxreplace"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.rfind

- Kind: function
- Signature: (s, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### string.rindex

- Kind: function
- Signature: (s, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "s"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### string.rjust

- Kind: function
- Signature: (s, width, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "width"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### string.rsplit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "s", 
      "sep", 
      "maxsplit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "-1"
    ], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.rstrip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "chars"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.split

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "s", 
      "sep", 
      "maxsplit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "-1"
    ], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.splitfields

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "s", 
      "sep", 
      "maxsplit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "-1"
    ], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.strip

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "s", 
      "chars"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.swapcase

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
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.translate

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "s", 
      "table", 
      "deletions"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.upper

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
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### string.uppercase

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### string.whitespace

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### string.zfill

- Kind: function
- Signature: (x, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "x", 
      "width"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/string.py", 
    "first_line": 460, 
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

- string.Formatter — DECLARES_METHOD → string.Formatter._vformat (Runtime class dictionary)
- string.Formatter — DECLARES_METHOD → string.Formatter.check_unused_args (Runtime class dictionary)
- string.Formatter — DECLARES_METHOD → string.Formatter.convert_field (Runtime class dictionary)
- string.Formatter — DECLARES_METHOD → string.Formatter.format (Runtime class dictionary)
- string.Formatter — DECLARES_METHOD → string.Formatter.format_field (Runtime class dictionary)
- string.Formatter — DECLARES_METHOD → string.Formatter.get_field (Runtime class dictionary)
- string.Formatter — DECLARES_METHOD → string.Formatter.get_value (Runtime class dictionary)
- string.Formatter — DECLARES_METHOD → string.Formatter.parse (Runtime class dictionary)
- string.Formatter — DECLARES_METHOD → string.Formatter.vformat (Runtime class dictionary)
- string.Formatter — INHERITS → __builtin__.object (Runtime class __bases__)
- string.Template — DECLARES_METHOD → string.Template._invalid (Runtime class dictionary)
- string.Template — DECLARES_METHOD → string.Template.safe_substitute (Runtime class dictionary)
- string.Template — DECLARES_METHOD → string.Template.substitute (Runtime class dictionary)
- string.Template — INHERITS → __builtin__.object (Runtime class __bases__)
- string._TemplateMetaclass — INHERITS → __builtin__.type (Runtime class __bases__)
- string._float — INHERITS → __builtin__.object (Runtime class __bases__)
- string._int — INHERITS → __builtin__.object (Runtime class __bases__)
- string._long — INHERITS → __builtin__.object (Runtime class __bases__)
- string.atof_error — INHERITS → exceptions.StandardError (Runtime class __bases__)
- string.atoi_error — INHERITS → exceptions.StandardError (Runtime class __bases__)
- string.atol_error — INHERITS → exceptions.StandardError (Runtime class __bases__)
- string.index_error — INHERITS → exceptions.StandardError (Runtime class __bases__)
- string — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:32Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 23 relationships.
