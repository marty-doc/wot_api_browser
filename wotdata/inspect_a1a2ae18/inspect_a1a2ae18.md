# inspect runtime API

- Module: inspect
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:14Z
- Symbols: 113
- Resources: 0

## Runtime symbols

### inspect

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "ArgInfo", 
    "ArgSpec", 
    "Arguments", 
    "Attribute", 
    "BlockFinder", 
    "CO_GENERATOR", 
    "CO_NESTED", 
    "CO_NEWLOCALS", 
    "CO_NOFREE", 
    "CO_OPTIMIZED", 
    "CO_VARARGS", 
    "CO_VARKEYWORDS", 
    "EndOfBlock", 
    "ModuleInfo", 
    "TPFLAGS_IS_ABSTRACT", 
    "Traceback", 
    "_filesbymodname", 
    "_searchbases", 
    "attrgetter", 
    "classify_class_attrs", 
    "cleandoc", 
    "currentframe", 
    "dis", 
    "findsource", 
    "formatargspec", 
    "formatargvalues", 
    "getabsfile", 
    "getargs", 
    "getargspec", 
    "getargvalues", 
    "getblock", 
    "getcallargs", 
    "getclasstree", 
    "getcomments", 
    "getdoc", 
    "getfile", 
    "getframeinfo", 
    "getinnerframes", 
    "getlineno", 
    "getmembers", 
    "getmodule", 
    "getmoduleinfo", 
    "getmodulename", 
    "getmro", 
    "getouterframes", 
    "getsource", 
    "getsourcefile", 
    "getsourcelines", 
    "imp", 
    "indentsize", 
    "isabstract", 
    "isbuiltin", 
    "isclass", 
    "iscode", 
    "isdatadescriptor", 
    "isframe", 
    "isfunction", 
    "isgenerator", 
    "isgeneratorfunction", 
    "isgetsetdescriptor", 
    "ismemberdescriptor", 
    "ismethod", 
    "ismethoddescriptor", 
    "ismodule", 
    "isroutine", 
    "istraceback", 
    "joinseq", 
    "linecache", 
    "modulesbyfile", 
    "namedtuple", 
    "os", 
    "re", 
    "stack", 
    "string", 
    "strseq", 
    "sys", 
    "tokenize", 
    "trace", 
    "types", 
    "walktree"
  ]
}

### inspect.ArgInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ArgInfo(args, varargs, keywords, locals)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "keywords", 
    "locals", 
    "varargs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### inspect.ArgInfo._asdict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Return a new OrderedDict which maps field names to their values

Attributes JSON:
{
  "owner_class": "inspect.ArgInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.ArgInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ArgInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "inspect.ArgInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.ArgInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ArgInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "inspect.ArgInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### inspect.ArgInfo.args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgInfo"
}

### inspect.ArgInfo.keywords

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgInfo"
}

### inspect.ArgInfo.locals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgInfo"
}

### inspect.ArgInfo.varargs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgInfo"
}

### inspect.ArgSpec

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ArgSpec(args, varargs, keywords, defaults)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "defaults", 
    "keywords", 
    "varargs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### inspect.ArgSpec._asdict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Return a new OrderedDict which maps field names to their values

Attributes JSON:
{
  "owner_class": "inspect.ArgSpec", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.ArgSpec._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ArgSpec object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "inspect.ArgSpec", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.ArgSpec._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ArgSpec object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "inspect.ArgSpec", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### inspect.ArgSpec.args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgSpec"
}

### inspect.ArgSpec.defaults

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgSpec"
}

### inspect.ArgSpec.keywords

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgSpec"
}

### inspect.ArgSpec.varargs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ArgSpec"
}

### inspect.Arguments

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Arguments(args, varargs, keywords)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "args", 
    "keywords", 
    "varargs"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### inspect.Arguments._asdict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Return a new OrderedDict which maps field names to their values

Attributes JSON:
{
  "owner_class": "inspect.Arguments", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.Arguments._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Arguments object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "inspect.Arguments", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.Arguments._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Arguments object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "inspect.Arguments", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### inspect.Arguments.args

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Arguments"
}

### inspect.Arguments.keywords

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Arguments"
}

### inspect.Arguments.varargs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Arguments"
}

### inspect.Attribute

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attribute(name, kind, defining_class, object)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "defining_class", 
    "kind", 
    "name", 
    "object"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### inspect.Attribute._asdict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Return a new OrderedDict which maps field names to their values

Attributes JSON:
{
  "owner_class": "inspect.Attribute", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.Attribute._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Attribute object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "inspect.Attribute", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.Attribute._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Attribute object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "inspect.Attribute", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### inspect.Attribute.defining_class

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Attribute"
}

### inspect.Attribute.kind

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Attribute"
}

### inspect.Attribute.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Attribute"
}

### inspect.Attribute.object

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Attribute"
}

### inspect.BlockFinder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "tokeneater"
  ], 
  "bases": []
}

### inspect.BlockFinder.tokeneater

- Kind: method
- Signature: (self, type, token, srow_scol, erow_ecol, line)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "inspect.BlockFinder", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "type", 
      "token", 
      "srow_scol", 
      "erow_ecol", 
      "line"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.CO_GENERATOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### inspect.CO_NESTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### inspect.CO_NEWLOCALS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### inspect.CO_NOFREE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### inspect.CO_OPTIMIZED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### inspect.CO_VARARGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### inspect.CO_VARKEYWORDS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### inspect.EndOfBlock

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

### inspect.ModuleInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ModuleInfo(name, suffix, mode, module_type)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "mode", 
    "module_type", 
    "name", 
    "suffix"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### inspect.ModuleInfo._asdict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Return a new OrderedDict which maps field names to their values

Attributes JSON:
{
  "owner_class": "inspect.ModuleInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.ModuleInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ModuleInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "inspect.ModuleInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.ModuleInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ModuleInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "inspect.ModuleInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### inspect.ModuleInfo.mode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ModuleInfo"
}

### inspect.ModuleInfo.module_type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ModuleInfo"
}

### inspect.ModuleInfo.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ModuleInfo"
}

### inspect.ModuleInfo.suffix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.ModuleInfo"
}

### inspect.TPFLAGS_IS_ABSTRACT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### inspect.Traceback

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Traceback(filename, lineno, function, code_context, index)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "code_context", 
    "filename", 
    "function", 
    "index", 
    "lineno"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### inspect.Traceback._asdict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Return a new OrderedDict which maps field names to their values

Attributes JSON:
{
  "owner_class": "inspect.Traceback", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.Traceback._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new Traceback object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "inspect.Traceback", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.Traceback._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new Traceback object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "inspect.Traceback", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### inspect.Traceback.code_context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Traceback"
}

### inspect.Traceback.filename

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Traceback"
}

### inspect.Traceback.function

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Traceback"
}

### inspect.Traceback.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Traceback"
}

### inspect.Traceback.lineno

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "inspect.Traceback"
}

### inspect._searchbases

- Kind: function
- Signature: (cls, accum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "accum"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.attrgetter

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

### inspect.classify_class_attrs

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.cleandoc

- Kind: function
- Signature: (doc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "doc"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.currentframe

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

_getframe([depth]) -> frameobject

Return a frame object from the call stack.  If optional integer depth is
given, return the frame object that many calls below the top of the stack.
If that is deeper than the call stack, ValueError is raised.  The default
for depth is zero, returning the frame at the top of the call stack.

This function should be used for internal and specialized
purposes only.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "_getframe([depth]) -> frameobject\n\nReturn a frame object from the call stack.  If optional integer depth is\ngiven, return the frame object that many calls below the top of the stack.\nIf that is deeper than the call stack, ValueError is raised.  The default\nfor depth is zero, returning the frame at the top of the call stack.\n\nThis function should be used for internal and specialized\npurposes only.", 
    "kind": "native_callable"
  }
}

### inspect.findsource

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.formatargspec

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "args", 
      "varargs", 
      "varkw", 
      "defaults", 
      "formatarg", 
      "formatvarargs", 
      "formatvarkw", 
      "formatvalue", 
      "join"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.function>", 
      "<default:__builtin__.function>", 
      "<default:__builtin__.function>", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.formatargvalues

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "args", 
      "varargs", 
      "varkw", 
      "locals", 
      "formatarg", 
      "formatvarargs", 
      "formatvarkw", 
      "formatvalue", 
      "join"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.type>", 
      "<default:__builtin__.function>", 
      "<default:__builtin__.function>", 
      "<default:__builtin__.function>", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getabsfile

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "object", 
      "_filename"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 459, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getargs

- Kind: function
- Signature: (co)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "co"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getargspec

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
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getargvalues

- Kind: function
- Signature: (frame)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "frame"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getblock

- Kind: function
- Signature: (lines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "lines"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getcallargs

- Kind: function
- Signature: (func, *positional, **named)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 15, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 904, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### inspect.getclasstree

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "classes", 
      "unique"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getcomments

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getdoc

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getfile

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getframeinfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "frame", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getinnerframes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tb", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getlineno

- Kind: function
- Signature: (frame)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "frame"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getmembers

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "object", 
      "predicate"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getmodule

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "object", 
      "_filename"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getmoduleinfo

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getmodulename

- Kind: function
- Signature: (path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "path"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getmro

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getouterframes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "frame", 
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 1040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getsource

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getsourcefile

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.getsourcelines

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.indentsize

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
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.isabstract

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.isbuiltin

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.isclass

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.iscode

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.isdatadescriptor

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.isframe

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.isfunction

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.isgenerator

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.isgeneratorfunction

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.isgetsetdescriptor

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.ismemberdescriptor

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.ismethod

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.ismethoddescriptor

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.ismodule

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.isroutine

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.istraceback

- Kind: function
- Signature: (object)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "object"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.joinseq

- Kind: function
- Signature: (seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "seq"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.namedtuple

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "typename", 
      "field_names", 
      "verbose", 
      "rename"
    ], 
    "code_flags": 66, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/common/Lib/collections.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.stack

- Kind: function
- Signature: (context=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.strseq

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "object", 
      "convert", 
      "join"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 847, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.trace

- Kind: function
- Signature: (context=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "context"
    ], 
    "code_flags": 67, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### inspect.walktree

- Kind: function
- Signature: (classes, children, parent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "classes", 
      "children", 
      "parent"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/inspect.py", 
    "first_line": 711, 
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

- inspect.ArgInfo — DECLARES_METHOD → inspect.ArgInfo._asdict (Runtime class dictionary)
- inspect.ArgInfo — DECLARES_METHOD → inspect.ArgInfo._make (Runtime class dictionary)
- inspect.ArgInfo — DECLARES_METHOD → inspect.ArgInfo._replace (Runtime class dictionary)
- inspect.ArgInfo — DECLARES_PROPERTY → inspect.ArgInfo.args (Runtime property descriptor)
- inspect.ArgInfo — DECLARES_PROPERTY → inspect.ArgInfo.keywords (Runtime property descriptor)
- inspect.ArgInfo — DECLARES_PROPERTY → inspect.ArgInfo.locals (Runtime property descriptor)
- inspect.ArgInfo — DECLARES_PROPERTY → inspect.ArgInfo.varargs (Runtime property descriptor)
- inspect.ArgInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- inspect.ArgSpec — DECLARES_METHOD → inspect.ArgSpec._asdict (Runtime class dictionary)
- inspect.ArgSpec — DECLARES_METHOD → inspect.ArgSpec._make (Runtime class dictionary)
- inspect.ArgSpec — DECLARES_METHOD → inspect.ArgSpec._replace (Runtime class dictionary)
- inspect.ArgSpec — DECLARES_PROPERTY → inspect.ArgSpec.args (Runtime property descriptor)
- inspect.ArgSpec — DECLARES_PROPERTY → inspect.ArgSpec.defaults (Runtime property descriptor)
- inspect.ArgSpec — DECLARES_PROPERTY → inspect.ArgSpec.keywords (Runtime property descriptor)
- inspect.ArgSpec — DECLARES_PROPERTY → inspect.ArgSpec.varargs (Runtime property descriptor)
- inspect.ArgSpec — INHERITS → __builtin__.tuple (Runtime class __bases__)
- inspect.Arguments — DECLARES_METHOD → inspect.Arguments._asdict (Runtime class dictionary)
- inspect.Arguments — DECLARES_METHOD → inspect.Arguments._make (Runtime class dictionary)
- inspect.Arguments — DECLARES_METHOD → inspect.Arguments._replace (Runtime class dictionary)
- inspect.Arguments — DECLARES_PROPERTY → inspect.Arguments.args (Runtime property descriptor)
- inspect.Arguments — DECLARES_PROPERTY → inspect.Arguments.keywords (Runtime property descriptor)
- inspect.Arguments — DECLARES_PROPERTY → inspect.Arguments.varargs (Runtime property descriptor)
- inspect.Arguments — INHERITS → __builtin__.tuple (Runtime class __bases__)
- inspect.Attribute — DECLARES_METHOD → inspect.Attribute._asdict (Runtime class dictionary)
- inspect.Attribute — DECLARES_METHOD → inspect.Attribute._make (Runtime class dictionary)
- inspect.Attribute — DECLARES_METHOD → inspect.Attribute._replace (Runtime class dictionary)
- inspect.Attribute — DECLARES_PROPERTY → inspect.Attribute.defining_class (Runtime property descriptor)
- inspect.Attribute — DECLARES_PROPERTY → inspect.Attribute.kind (Runtime property descriptor)
- inspect.Attribute — DECLARES_PROPERTY → inspect.Attribute.name (Runtime property descriptor)
- inspect.Attribute — DECLARES_PROPERTY → inspect.Attribute.object (Runtime property descriptor)
- inspect.Attribute — INHERITS → __builtin__.tuple (Runtime class __bases__)
- inspect.BlockFinder — DECLARES_METHOD → inspect.BlockFinder.tokeneater (Runtime class dictionary)
- inspect.EndOfBlock — INHERITS → exceptions.Exception (Runtime class __bases__)
- inspect.ModuleInfo — DECLARES_METHOD → inspect.ModuleInfo._asdict (Runtime class dictionary)
- inspect.ModuleInfo — DECLARES_METHOD → inspect.ModuleInfo._make (Runtime class dictionary)
- inspect.ModuleInfo — DECLARES_METHOD → inspect.ModuleInfo._replace (Runtime class dictionary)
- inspect.ModuleInfo — DECLARES_PROPERTY → inspect.ModuleInfo.mode (Runtime property descriptor)
- inspect.ModuleInfo — DECLARES_PROPERTY → inspect.ModuleInfo.module_type (Runtime property descriptor)
- inspect.ModuleInfo — DECLARES_PROPERTY → inspect.ModuleInfo.name (Runtime property descriptor)
- inspect.ModuleInfo — DECLARES_PROPERTY → inspect.ModuleInfo.suffix (Runtime property descriptor)
- inspect.ModuleInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- inspect.Traceback — DECLARES_METHOD → inspect.Traceback._asdict (Runtime class dictionary)
- inspect.Traceback — DECLARES_METHOD → inspect.Traceback._make (Runtime class dictionary)
- inspect.Traceback — DECLARES_METHOD → inspect.Traceback._replace (Runtime class dictionary)
- inspect.Traceback — DECLARES_PROPERTY → inspect.Traceback.code_context (Runtime property descriptor)
- inspect.Traceback — DECLARES_PROPERTY → inspect.Traceback.filename (Runtime property descriptor)
- inspect.Traceback — DECLARES_PROPERTY → inspect.Traceback.function (Runtime property descriptor)
- inspect.Traceback — DECLARES_PROPERTY → inspect.Traceback.index (Runtime property descriptor)
- inspect.Traceback — DECLARES_PROPERTY → inspect.Traceback.lineno (Runtime property descriptor)
- inspect.Traceback — INHERITS → __builtin__.tuple (Runtime class __bases__)
- inspect.attrgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- inspect — IMPORTS → dis (Runtime module namespace reference)
- inspect — IMPORTS → imp (Runtime module namespace reference)
- inspect — IMPORTS → linecache (Runtime module namespace reference)
- inspect — IMPORTS → os (Runtime module namespace reference)
- inspect — IMPORTS → re (Runtime module namespace reference)
- inspect — IMPORTS → string (Runtime module namespace reference)
- inspect — IMPORTS → sys (Runtime module namespace reference)
- inspect — IMPORTS → tokenize (Runtime module namespace reference)
- inspect — IMPORTS → types (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:14Z | runtime_introspection | Read-only REPL inventory: 113 symbols and 60 relationships.
