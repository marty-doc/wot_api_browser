# typing runtime API

- Module: typing
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:52Z
- Symbols: 152
- Resources: 0

## Runtime symbols

### typing

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 135, 
  "attribute_names": [
    "AbstractSet", 
    "Any", 
    "AnyMeta", 
    "AnyStr", 
    "BinaryIO", 
    "ByteString", 
    "CT_co", 
    "Callable", 
    "CallableMeta", 
    "ClassVar", 
    "ClassVarMeta", 
    "Container", 
    "ContextManager", 
    "Counter", 
    "DefaultDict", 
    "Deque", 
    "Dict", 
    "Final", 
    "FrozenSet", 
    "Generator", 
    "Generic", 
    "GenericMeta", 
    "Hashable", 
    "IO", 
    "ItemsView", 
    "Iterable", 
    "Iterator", 
    "KT", 
    "KeysView", 
    "List", 
    "Literal", 
    "Mapping", 
    "MappingView", 
    "Match", 
    "MutableMapping", 
    "MutableSequence", 
    "MutableSet", 
    "NamedTuple", 
    "NewType", 
    "NoReturn", 
    "NoReturnMeta", 
    "Optional", 
    "OptionalMeta", 
    "Pattern", 
    "Protocol", 
    "Reversible", 
    "Sequence", 
    "Set", 
    "Sized", 
    "SupportsAbs", 
    "SupportsComplex", 
    "SupportsFloat", 
    "SupportsIndex", 
    "SupportsInt", 
    "T", 
    "TYPE_CHECKING", 
    "T_co", 
    "T_contra", 
    "Text", 
    "TextIO", 
    "Tuple", 
    "TupleMeta", 
    "Type", 
    "TypeVar", 
    "TypeVarMeta", 
    "TypedDict", 
    "TypingMeta", 
    "Union", 
    "UnionMeta", 
    "VT", 
    "VT_co", 
    "V_co", 
    "ValuesView", 
    "_Any", 
    "_ClassVar", 
    "_Final", 
    "_FinalMeta", 
    "_FinalTypingBase", 
    "_ForwardRef", 
    "_G_base", 
    "_Literal", 
    "_LiteralMeta", 
    "_NoReturn", 
    "_Optional", 
    "_PROTO_WHITELIST", 
    "_ProtocolMeta", 
    "_TypeAlias", 
    "_TypedDictMeta", 
    "_TypingBase", 
    "_TypingEllipsis", 
    "_TypingEmpty", 
    "_Union", 
    "_check_fails", 
    "_check_generic", 
    "_cleanups", 
    "_copy_generic", 
    "_dict_new", 
    "_eval_type", 
    "_generic_new", 
    "_get_defaults", 
    "_get_type_vars", 
    "_make_subclasshook", 
    "_next_in_mro", 
    "_overload_dummy", 
    "_qualname", 
    "_remove_dups_flatten", 
    "_replace_arg", 
    "_subs_tree", 
    "_tp_cache", 
    "_trim_name", 
    "_type_check", 
    "_type_repr", 
    "_type_vars", 
    "_typeddict_new", 
    "abc", 
    "absolute_import", 
    "abstractmethod", 
    "abstractproperty", 
    "cast", 
    "collections", 
    "collections_abc", 
    "copy", 
    "final", 
    "functools", 
    "get_type_hints", 
    "io", 
    "no_type_check", 
    "no_type_check_decorator", 
    "overload", 
    "re", 
    "runtime_checkable", 
    "stdlib_re", 
    "sys", 
    "types", 
    "unicode_literals"
  ]
}

### typing.AbstractSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Set", 
    "_abcoll.Sized", 
    "typing.Iterable", 
    "typing.Container"
  ]
}

### typing.AnyMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "typing.TypingMeta"
  ]
}

### typing.BinaryIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "write"
  ], 
  "bases": [
    "typing.IO"
  ]
}

### typing.BinaryIO.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.BinaryIO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.ByteString

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Sequence"
  ]
}

### typing.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### typing.CallableMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_tree_repr"
  ], 
  "bases": [
    "typing.GenericMeta"
  ]
}

### typing.CallableMeta._tree_repr

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.CallableMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.ClassVarMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "typing.TypingMeta"
  ]
}

### typing.Container

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Container", 
    "typing.Generic"
  ]
}

### typing.ContextManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

### typing.Counter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "collections.Counter", 
    "typing.Dict"
  ]
}

### typing.DefaultDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "collections.defaultdict", 
    "typing.MutableMapping"
  ]
}

### typing.Deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "collections.deque", 
    "typing.MutableSequence"
  ]
}

### typing.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### typing.FrozenSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.frozenset", 
    "typing.AbstractSet"
  ]
}

### typing.Generator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Iterator"
  ]
}

### typing.Generic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### typing.GenericMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_eval_type", 
    "_get_type_vars", 
    "_subs_tree", 
    "_tree_repr"
  ], 
  "bases": [
    "typing.TypingMeta", 
    "abc.ABCMeta"
  ]
}

### typing.GenericMeta._abc_negative_cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "typing.GenericMeta"
}

### typing.GenericMeta._abc_negative_cache_version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "typing.GenericMeta"
}

### typing.GenericMeta._eval_type

- Kind: method
- Signature: (self, globalns, localns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.GenericMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "globalns", 
      "localns"
    ], 
    "code_flags": 147459, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.GenericMeta._get_type_vars

- Kind: method
- Signature: (self, tvars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.GenericMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tvars"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.GenericMeta._subs_tree

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.GenericMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tvars", 
      "args"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.GenericMeta._tree_repr

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.GenericMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.Hashable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### typing.IO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "close", 
    "closed", 
    "fileno", 
    "flush", 
    "isatty", 
    "mode", 
    "name", 
    "read", 
    "readable", 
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
    "typing.Generic"
  ]
}

### typing.IO.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.IO.closed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.IO"
}

### typing.IO.fileno

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.IO.flush

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.IO.isatty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.IO.mode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.IO"
}

### typing.IO.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.IO"
}

### typing.IO.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.IO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "n"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.IO.readable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.IO.readline

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.IO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "limit"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.IO.readlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.IO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.IO.seek

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.IO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "offset", 
      "whence"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.IO.seekable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.IO.tell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.IO.truncate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.IO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 147523, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.IO.writable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.IO", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.IO.write

- Kind: method
- Signature: (self, s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.IO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "s"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.IO.writelines

- Kind: method
- Signature: (self, lines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.IO", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lines"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.ItemsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.ItemsView", 
    "typing.MappingView", 
    "typing.AbstractSet"
  ]
}

### typing.Iterable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterable", 
    "typing.Generic"
  ]
}

### typing.Iterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterator", 
    "typing.Iterable"
  ]
}

### typing.KeysView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.KeysView", 
    "typing.MappingView", 
    "typing.AbstractSet"
  ]
}

### typing.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### typing.Mapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Mapping", 
    "_abcoll.Sized", 
    "typing.Iterable", 
    "typing.Container"
  ]
}

### typing.MappingView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.MappingView", 
    "_abcoll.Sized", 
    "typing.Iterable"
  ]
}

### typing.MutableMapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.MutableMapping", 
    "typing.Mapping"
  ]
}

### typing.MutableSequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.MutableSequence", 
    "typing.Sequence"
  ]
}

### typing.MutableSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.MutableSet", 
    "typing.AbstractSet"
  ]
}

### typing.NamedTuple

- Kind: function
- Signature: (typename, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "typename", 
      "fields"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.NewType

- Kind: function
- Signature: (name, tp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "tp"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.NoReturnMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "typing.TypingMeta"
  ]
}

### typing.OptionalMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "typing.TypingMeta"
  ]
}

### typing.Protocol

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_callable_members_only", 
    "_gorg", 
    "_is_protocol"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### typing.Reversible

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_callable_members_only", 
    "_gorg", 
    "_is_protocol", 
    "_is_runtime_protocol"
  ], 
  "bases": [
    "typing.Protocol"
  ]
}

### typing.Sequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Sequence", 
    "_abcoll.Sized", 
    "typing.Iterable", 
    "typing.Container"
  ]
}

### typing.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### typing.Sized

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### typing.SupportsAbs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_callable_members_only", 
    "_gorg", 
    "_is_protocol", 
    "_is_runtime_protocol"
  ], 
  "bases": [
    "typing.Protocol"
  ]
}

### typing.SupportsComplex

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_callable_members_only", 
    "_gorg", 
    "_is_protocol", 
    "_is_runtime_protocol"
  ], 
  "bases": [
    "typing.Protocol"
  ]
}

### typing.SupportsFloat

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_callable_members_only", 
    "_gorg", 
    "_is_protocol", 
    "_is_runtime_protocol"
  ], 
  "bases": [
    "typing.Protocol"
  ]
}

### typing.SupportsIndex

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_callable_members_only", 
    "_gorg", 
    "_is_protocol", 
    "_is_runtime_protocol"
  ], 
  "bases": [
    "typing.Protocol"
  ]
}

### typing.SupportsInt

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_callable_members_only", 
    "_gorg", 
    "_is_protocol", 
    "_is_runtime_protocol"
  ], 
  "bases": [
    "typing.Protocol"
  ]
}

### typing.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### typing.Text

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

### typing.TextIO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "buffer", 
    "encoding", 
    "errors", 
    "line_buffering", 
    "newlines"
  ], 
  "bases": [
    "typing.IO"
  ]
}

### typing.TextIO.buffer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.TextIO"
}

### typing.TextIO.encoding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.TextIO"
}

### typing.TextIO.errors

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.TextIO"
}

### typing.TextIO.line_buffering

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.TextIO"
}

### typing.TextIO.newlines

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "typing.TextIO"
}

### typing.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### typing.TupleMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "typing.GenericMeta"
  ]
}

### typing.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

### typing.TypeVar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_get_type_vars"
  ], 
  "bases": [
    "typing._TypingBase"
  ]
}

### typing.TypeVar._get_type_vars

- Kind: method
- Signature: (self, tvars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.TypeVar", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tvars"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.TypeVarMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "typing.TypingMeta"
  ]
}

### typing.TypedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

A simple typed name space. At runtime it is equivalent to a plain dict.

    TypedDict creates a dictionary type that expects all of its
    instances to have a certain set of keys, with each key
    associated with a value of a consistent type. This expectation
    is not checked at runtime but is only enforced by type checkers.
    Usage::

        Point2D = TypedDict('Point2D', {'x': int, 'y': int, 'label': str})

        a: Point2D = {'x': 1, 'y': 2, 'label': 'good'}  # OK
        b: Point2D = {'z': 3, 'label': 'bad'}           # Fails type check

        assert Point2D(x=1, y=2, label='first') == dict(x=1, y=2, label='first')

    The type info could be accessed via Point2D.__annotations__. TypedDict
    supports an additional equivalent form::

        Point2D = TypedDict('Point2D', x=int, y=int, label=str)
    

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### typing.TypingMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_eval_type", 
    "_get_type_vars", 
    "_is_protocol", 
    "assert_no_subclassing"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

### typing.TypingMeta._eval_type

- Kind: method
- Signature: (self, globalns, localns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.TypingMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "globalns", 
      "localns"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.TypingMeta._get_type_vars

- Kind: method
- Signature: (self, tvars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.TypingMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tvars"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.TypingMeta.assert_no_subclassing

- Kind: method
- Signature: (cls, bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing.TypingMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bases"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.UnionMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "typing.TypingMeta"
  ]
}

### typing.ValuesView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.ValuesView", 
    "typing.MappingView"
  ]
}

### typing._Any

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "typing._FinalTypingBase"
  ]
}

### typing._ClassVar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_eval_type"
  ], 
  "bases": [
    "typing._FinalTypingBase"
  ]
}

### typing._ClassVar._eval_type

- Kind: method
- Signature: (self, globalns, localns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing._ClassVar", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "globalns", 
      "localns"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._Final

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_eval_type"
  ], 
  "bases": [
    "typing._FinalTypingBase"
  ]
}

### typing._Final._eval_type

- Kind: method
- Signature: (self, globalns, localns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing._Final", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "globalns", 
      "localns"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._FinalMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "typing.TypingMeta"
  ]
}

### typing._FinalTypingBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "typing._TypingBase"
  ]
}

### typing._ForwardRef

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_eval_type"
  ], 
  "bases": [
    "typing._TypingBase"
  ]
}

### typing._ForwardRef._eval_type

- Kind: method
- Signature: (self, globalns, localns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing._ForwardRef", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "globalns", 
      "localns"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._G_base

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "close", 
    "gi_code", 
    "gi_frame", 
    "gi_running", 
    "next", 
    "send", 
    "throw"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### typing._Literal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_eval_type"
  ], 
  "bases": [
    "typing._FinalTypingBase"
  ]
}

### typing._Literal._eval_type

- Kind: method
- Signature: (self, globalns, localns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing._Literal", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "globalns", 
      "localns"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._LiteralMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "typing.TypingMeta"
  ]
}

### typing._NoReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "typing._FinalTypingBase"
  ]
}

### typing._Optional

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "typing._FinalTypingBase"
  ]
}

### typing._ProtocolMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_get_protocol_attrs"
  ], 
  "bases": [
    "typing.GenericMeta"
  ]
}

### typing._ProtocolMeta._get_protocol_attrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing._ProtocolMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._TypeAlias

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "impl_type", 
    "name", 
    "type_checker", 
    "type_var"
  ], 
  "bases": [
    "typing._TypingBase"
  ]
}

### typing._TypedDictMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### typing._TypingBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_eval_type", 
    "_get_type_vars"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### typing._TypingBase._eval_type

- Kind: method
- Signature: (self, globalns, localns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing._TypingBase", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "globalns", 
      "localns"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._TypingBase._get_type_vars

- Kind: method
- Signature: (self, tvars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing._TypingBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tvars"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._TypingEllipsis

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

### typing._TypingEmpty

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

### typing._Union

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_eval_type", 
    "_get_type_vars", 
    "_subs_tree", 
    "_tree_repr"
  ], 
  "bases": [
    "typing._FinalTypingBase"
  ]
}

### typing._Union._eval_type

- Kind: method
- Signature: (self, globalns, localns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing._Union", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "globalns", 
      "localns"
    ], 
    "code_flags": 147459, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._Union._get_type_vars

- Kind: method
- Signature: (self, tvars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing._Union", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tvars"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._Union._subs_tree

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing._Union", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tvars", 
      "args"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1052, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._Union._tree_repr

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "typing._Union", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1028, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._check_fails

- Kind: function
- Signature: (cls, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "other"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._check_generic

- Kind: function
- Signature: (cls, parameters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "parameters"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._copy_generic

- Kind: function
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._dict_new

- Kind: function
- Signature: (cls, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 147535, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2274, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### typing._eval_type

- Kind: function
- Signature: (t, globalns, localns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "t", 
      "globalns", 
      "localns"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._generic_new

- Kind: function
- Signature: (base_cls, cls, *args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "base_cls", 
      "cls"
    ], 
    "code_flags": 147535, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1447, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### typing._get_defaults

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
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._get_type_vars

- Kind: function
- Signature: (types, tvars)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "types", 
      "tvars"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._make_subclasshook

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
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._next_in_mro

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
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._overload_dummy

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 147535, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1727, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### typing._qualname

- Kind: function
- Signature: (x)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "x"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._remove_dups_flatten

- Kind: function
- Signature: (parameters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "parameters"
    ], 
    "code_flags": 147459, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._replace_arg

- Kind: function
- Signature: (arg, tvars, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "arg", 
      "tvars", 
      "args"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._subs_tree

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tvars", 
      "args"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._tp_cache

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
    "code_flags": 147459, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._trim_name

- Kind: function
- Signature: (nm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nm"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._type_check

- Kind: function
- Signature: (arg, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "arg", 
      "msg"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._type_repr

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._type_vars

- Kind: function
- Signature: (types)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "types"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing._typeddict_new

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "_typename", 
      "_fields"
    ], 
    "code_flags": 147531, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### typing.abstractmethod

- Kind: function
- Signature: (funcobj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "funcobj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/abc.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.abstractproperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### typing.cast

- Kind: function
- Signature: (typ, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "typ", 
      "val"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.final

- Kind: function
- Signature: (f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "f"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.get_type_hints

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "obj", 
      "globalns", 
      "localns"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.io

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BinaryIO", 
    "IO", 
    "TextIO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### typing.no_type_check

- Kind: function
- Signature: (arg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arg"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.no_type_check_decorator

- Kind: function
- Signature: (decorator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "decorator"
    ], 
    "code_flags": 147459, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.overload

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
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### typing.re

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "Match", 
    "Pattern"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### typing.runtime_checkable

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
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 1920, 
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

- typing.AbstractSet — INHERITS → _abcoll.Set (Runtime class __bases__)
- typing.AbstractSet — INHERITS → _abcoll.Sized (Runtime class __bases__)
- typing.AbstractSet — INHERITS → typing.Container (Runtime class __bases__)
- typing.AbstractSet — INHERITS → typing.Iterable (Runtime class __bases__)
- typing.AnyMeta — INHERITS → typing.TypingMeta (Runtime class __bases__)
- typing.BinaryIO — DECLARES_METHOD → typing.BinaryIO.write (Runtime class dictionary)
- typing.BinaryIO — INHERITS → typing.IO (Runtime class __bases__)
- typing.ByteString — INHERITS → typing.Sequence (Runtime class __bases__)
- typing.CallableMeta — DECLARES_METHOD → typing.CallableMeta._tree_repr (Runtime class dictionary)
- typing.CallableMeta — INHERITS → typing.GenericMeta (Runtime class __bases__)
- typing.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- typing.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- typing.ClassVarMeta — INHERITS → typing.TypingMeta (Runtime class __bases__)
- typing.Container — INHERITS → _abcoll.Container (Runtime class __bases__)
- typing.Container — INHERITS → typing.Generic (Runtime class __bases__)
- typing.ContextManager — INHERITS → typing.Generic (Runtime class __bases__)
- typing.Counter — INHERITS → collections.Counter (Runtime class __bases__)
- typing.Counter — INHERITS → typing.Dict (Runtime class __bases__)
- typing.DefaultDict — INHERITS → collections.defaultdict (Runtime class __bases__)
- typing.DefaultDict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- typing.Deque — INHERITS → collections.deque (Runtime class __bases__)
- typing.Deque — INHERITS → typing.MutableSequence (Runtime class __bases__)
- typing.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- typing.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- typing.FrozenSet — INHERITS → __builtin__.frozenset (Runtime class __bases__)
- typing.FrozenSet — INHERITS → typing.AbstractSet (Runtime class __bases__)
- typing.Generator — INHERITS → typing.Iterator (Runtime class __bases__)
- typing.GenericMeta — DECLARES_METHOD → typing.GenericMeta._eval_type (Runtime class dictionary)
- typing.GenericMeta — DECLARES_METHOD → typing.GenericMeta._get_type_vars (Runtime class dictionary)
- typing.GenericMeta — DECLARES_METHOD → typing.GenericMeta._subs_tree (Runtime class dictionary)
- typing.GenericMeta — DECLARES_METHOD → typing.GenericMeta._tree_repr (Runtime class dictionary)
- typing.GenericMeta — DECLARES_PROPERTY → typing.GenericMeta._abc_negative_cache (Runtime property descriptor)
- typing.GenericMeta — DECLARES_PROPERTY → typing.GenericMeta._abc_negative_cache_version (Runtime property descriptor)
- typing.GenericMeta — INHERITS → abc.ABCMeta (Runtime class __bases__)
- typing.GenericMeta — INHERITS → typing.TypingMeta (Runtime class __bases__)
- typing.Generic — INHERITS → __builtin__.object (Runtime class __bases__)
- typing.Hashable — INHERITS → __builtin__.object (Runtime class __bases__)
- typing.IO — DECLARES_METHOD → typing.IO.close (Runtime class dictionary)
- typing.IO — DECLARES_METHOD → typing.IO.fileno (Runtime class dictionary)
- typing.IO — DECLARES_METHOD → typing.IO.flush (Runtime class dictionary)
- typing.IO — DECLARES_METHOD → typing.IO.isatty (Runtime class dictionary)
- typing.IO — DECLARES_METHOD → typing.IO.read (Runtime class dictionary)
- typing.IO — DECLARES_METHOD → typing.IO.readable (Runtime class dictionary)
- typing.IO — DECLARES_METHOD → typing.IO.readline (Runtime class dictionary)
- typing.IO — DECLARES_METHOD → typing.IO.readlines (Runtime class dictionary)
- typing.IO — DECLARES_METHOD → typing.IO.seek (Runtime class dictionary)
- typing.IO — DECLARES_METHOD → typing.IO.seekable (Runtime class dictionary)
- typing.IO — DECLARES_METHOD → typing.IO.tell (Runtime class dictionary)
- typing.IO — DECLARES_METHOD → typing.IO.truncate (Runtime class dictionary)
- typing.IO — DECLARES_METHOD → typing.IO.writable (Runtime class dictionary)
- typing.IO — DECLARES_METHOD → typing.IO.write (Runtime class dictionary)
- typing.IO — DECLARES_METHOD → typing.IO.writelines (Runtime class dictionary)
- typing.IO — DECLARES_PROPERTY → typing.IO.closed (Runtime property descriptor)
- typing.IO — DECLARES_PROPERTY → typing.IO.mode (Runtime property descriptor)
- typing.IO — DECLARES_PROPERTY → typing.IO.name (Runtime property descriptor)
- typing.IO — INHERITS → typing.Generic (Runtime class __bases__)
- typing.ItemsView — INHERITS → _abcoll.ItemsView (Runtime class __bases__)
- typing.ItemsView — INHERITS → typing.AbstractSet (Runtime class __bases__)
- typing.ItemsView — INHERITS → typing.MappingView (Runtime class __bases__)
- typing.Iterable — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- typing.Iterable — INHERITS → typing.Generic (Runtime class __bases__)
- typing.Iterator — INHERITS → _abcoll.Iterator (Runtime class __bases__)
- typing.Iterator — INHERITS → typing.Iterable (Runtime class __bases__)
- typing.KeysView — INHERITS → _abcoll.KeysView (Runtime class __bases__)
- typing.KeysView — INHERITS → typing.AbstractSet (Runtime class __bases__)
- typing.KeysView — INHERITS → typing.MappingView (Runtime class __bases__)
- typing.List — INHERITS → __builtin__.list (Runtime class __bases__)
- typing.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- typing.MappingView — INHERITS → _abcoll.MappingView (Runtime class __bases__)
- typing.MappingView — INHERITS → _abcoll.Sized (Runtime class __bases__)
- typing.MappingView — INHERITS → typing.Iterable (Runtime class __bases__)
- typing.Mapping — INHERITS → _abcoll.Mapping (Runtime class __bases__)
- typing.Mapping — INHERITS → _abcoll.Sized (Runtime class __bases__)
- typing.Mapping — INHERITS → typing.Container (Runtime class __bases__)
- typing.Mapping — INHERITS → typing.Iterable (Runtime class __bases__)
- typing.MutableMapping — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- typing.MutableMapping — INHERITS → typing.Mapping (Runtime class __bases__)
- typing.MutableSequence — INHERITS → _abcoll.MutableSequence (Runtime class __bases__)
- typing.MutableSequence — INHERITS → typing.Sequence (Runtime class __bases__)
- typing.MutableSet — INHERITS → _abcoll.MutableSet (Runtime class __bases__)
- typing.MutableSet — INHERITS → typing.AbstractSet (Runtime class __bases__)
- typing.NoReturnMeta — INHERITS → typing.TypingMeta (Runtime class __bases__)
- typing.OptionalMeta — INHERITS → typing.TypingMeta (Runtime class __bases__)
- typing.Protocol — INHERITS → __builtin__.object (Runtime class __bases__)
- typing.Reversible — INHERITS → typing.Protocol (Runtime class __bases__)
- typing.Sequence — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- typing.Sequence — INHERITS → _abcoll.Sized (Runtime class __bases__)
- typing.Sequence — INHERITS → typing.Container (Runtime class __bases__)
- typing.Sequence — INHERITS → typing.Iterable (Runtime class __bases__)
- typing.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- typing.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- typing.Sized — INHERITS → __builtin__.object (Runtime class __bases__)
- typing.SupportsAbs — INHERITS → typing.Protocol (Runtime class __bases__)
- typing.SupportsComplex — INHERITS → typing.Protocol (Runtime class __bases__)
- typing.SupportsFloat — INHERITS → typing.Protocol (Runtime class __bases__)
- typing.SupportsIndex — INHERITS → typing.Protocol (Runtime class __bases__)
- typing.SupportsInt — INHERITS → typing.Protocol (Runtime class __bases__)
- typing.TextIO — DECLARES_PROPERTY → typing.TextIO.buffer (Runtime property descriptor)
- typing.TextIO — DECLARES_PROPERTY → typing.TextIO.encoding (Runtime property descriptor)
- typing.TextIO — DECLARES_PROPERTY → typing.TextIO.errors (Runtime property descriptor)
- typing.TextIO — DECLARES_PROPERTY → typing.TextIO.line_buffering (Runtime property descriptor)
- typing.TextIO — DECLARES_PROPERTY → typing.TextIO.newlines (Runtime property descriptor)
- typing.TextIO — INHERITS → typing.IO (Runtime class __bases__)
- typing.Text — INHERITS → __builtin__.basestring (Runtime class __bases__)
- typing.TupleMeta — INHERITS → typing.GenericMeta (Runtime class __bases__)
- typing.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- typing.TypeVarMeta — INHERITS → typing.TypingMeta (Runtime class __bases__)
- typing.TypeVar — DECLARES_METHOD → typing.TypeVar._get_type_vars (Runtime class dictionary)
- typing.TypeVar — INHERITS → typing._TypingBase (Runtime class __bases__)
- typing.TypedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- typing.Type — INHERITS → typing.Generic (Runtime class __bases__)
- typing.TypingMeta — DECLARES_METHOD → typing.TypingMeta._eval_type (Runtime class dictionary)
- typing.TypingMeta — DECLARES_METHOD → typing.TypingMeta._get_type_vars (Runtime class dictionary)
- typing.TypingMeta — DECLARES_METHOD → typing.TypingMeta.assert_no_subclassing (Runtime class dictionary)
- typing.TypingMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- typing.UnionMeta — INHERITS → typing.TypingMeta (Runtime class __bases__)
- typing.ValuesView — INHERITS → _abcoll.ValuesView (Runtime class __bases__)
- typing.ValuesView — INHERITS → typing.MappingView (Runtime class __bases__)
- typing._Any — INHERITS → typing._FinalTypingBase (Runtime class __bases__)
- typing._ClassVar — DECLARES_METHOD → typing._ClassVar._eval_type (Runtime class dictionary)
- typing._ClassVar — INHERITS → typing._FinalTypingBase (Runtime class __bases__)
- typing._FinalMeta — INHERITS → typing.TypingMeta (Runtime class __bases__)
- typing._FinalTypingBase — INHERITS → typing._TypingBase (Runtime class __bases__)
- typing._Final — DECLARES_METHOD → typing._Final._eval_type (Runtime class dictionary)
- typing._Final — INHERITS → typing._FinalTypingBase (Runtime class __bases__)
- typing._ForwardRef — DECLARES_METHOD → typing._ForwardRef._eval_type (Runtime class dictionary)
- typing._ForwardRef — INHERITS → typing._TypingBase (Runtime class __bases__)
- typing._G_base — INHERITS → __builtin__.object (Runtime class __bases__)
- typing._LiteralMeta — INHERITS → typing.TypingMeta (Runtime class __bases__)
- typing._Literal — DECLARES_METHOD → typing._Literal._eval_type (Runtime class dictionary)
- typing._Literal — INHERITS → typing._FinalTypingBase (Runtime class __bases__)
- typing._NoReturn — INHERITS → typing._FinalTypingBase (Runtime class __bases__)
- typing._Optional — INHERITS → typing._FinalTypingBase (Runtime class __bases__)
- typing._ProtocolMeta — DECLARES_METHOD → typing._ProtocolMeta._get_protocol_attrs (Runtime class dictionary)
- typing._ProtocolMeta — INHERITS → typing.GenericMeta (Runtime class __bases__)
- typing._TypeAlias — INHERITS → typing._TypingBase (Runtime class __bases__)
- typing._TypedDictMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- typing._TypingBase — DECLARES_METHOD → typing._TypingBase._eval_type (Runtime class dictionary)
- typing._TypingBase — DECLARES_METHOD → typing._TypingBase._get_type_vars (Runtime class dictionary)
- typing._TypingBase — INHERITS → __builtin__.object (Runtime class __bases__)
- typing._TypingEllipsis — INHERITS → __builtin__.object (Runtime class __bases__)
- typing._TypingEmpty — INHERITS → __builtin__.object (Runtime class __bases__)
- typing._Union — DECLARES_METHOD → typing._Union._eval_type (Runtime class dictionary)
- typing._Union — DECLARES_METHOD → typing._Union._get_type_vars (Runtime class dictionary)
- typing._Union — DECLARES_METHOD → typing._Union._subs_tree (Runtime class dictionary)
- typing._Union — DECLARES_METHOD → typing._Union._tree_repr (Runtime class dictionary)
- typing._Union — INHERITS → typing._FinalTypingBase (Runtime class __bases__)
- typing.abstractproperty — INHERITS → __builtin__.property (Runtime class __bases__)
- typing.io — INHERITS → __builtin__.object (Runtime class __bases__)
- typing.re — INHERITS → __builtin__.object (Runtime class __bases__)
- typing — IMPORTS → abc (Runtime module namespace reference)
- typing — IMPORTS → collections (Runtime module namespace reference)
- typing — IMPORTS → copy (Runtime module namespace reference)
- typing — IMPORTS → functools (Runtime module namespace reference)
- typing — IMPORTS → re (Runtime module namespace reference)
- typing — IMPORTS → sys (Runtime module namespace reference)
- typing — IMPORTS → types (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:52Z | runtime_introspection | Read-only REPL inventory: 152 symbols and 158 relationships.
