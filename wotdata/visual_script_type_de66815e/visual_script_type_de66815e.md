# visual_script.type runtime API

- Module: visual_script.type
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:06Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### visual_script.type

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ASPECT", 
    "AllowVScriptStruct", 
    "Any", 
    "EDITOR_TYPE", 
    "Enumeration", 
    "IntEnum", 
    "List", 
    "VScriptEnum", 
    "VScriptStruct", 
    "VScriptStructField", 
    "VScriptType", 
    "absolute_import", 
    "getmembers", 
    "viewitems", 
    "viewvalues", 
    "with_metaclass"
  ]
}

### visual_script.type.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.type.AllowVScriptStruct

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

### visual_script.type.EDITOR_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMPLEX_KEY_SELECTOR", 
    "ENUM_SELECTOR", 
    "NONE", 
    "STR_KEY_SELECTOR", 
    "VEHICLE_NAME_SELECTOR", 
    "VEHICLE_PRESET_SELECTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.type.Enumeration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

<member '__doc__' of 'Enumeration' objects>

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_Enumeration__appendEnumItem", 
    "_Enumeration__appendEnumItems", 
    "_Enumeration__idxLookup", 
    "_Enumeration__lookup", 
    "all", 
    "inject", 
    "keys", 
    "lookup", 
    "of"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.type.Enumeration._Enumeration__appendEnumItem

- Kind: method
- Signature: (self, idx, enumItem, instance, uniqueNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.Enumeration", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "idx", 
      "enumItem", 
      "instance", 
      "uniqueNames"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.Enumeration._Enumeration__appendEnumItems

- Kind: method
- Signature: (self, enumList, instance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.Enumeration", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enumList", 
      "instance"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.Enumeration.all

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.Enumeration", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.Enumeration.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.Enumeration", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enumList", 
      "instance"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.Enumeration.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.Enumeration", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.Enumeration.lookup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.Enumeration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.Enumeration.of

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.Enumeration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/enumerations.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.IntEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

### visual_script.type.List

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

### visual_script.type.VScriptEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_vs_collectEnumEntries", 
    "slotType", 
    "vs_aspects", 
    "vs_enum", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.type.VScriptEnum._vs_collectEnumEntries

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptEnum.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptEnum.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptEnum.vs_enum

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptEnum.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptEnum", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptStruct

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_fields", 
    "vs_module", 
    "vs_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.type.VScriptStruct.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptStruct", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptStruct.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptStruct", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptStruct.vs_module

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptStruct", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptStruct.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptStruct", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptStructField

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

### visual_script.type.VScriptType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "slotType", 
    "vs_aspects", 
    "vs_connectionColor", 
    "vs_editor", 
    "vs_equals", 
    "vs_fromString", 
    "vs_iconConnected", 
    "vs_iconDisconnected", 
    "vs_name", 
    "vs_pyType", 
    "vs_toString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### visual_script.type.VScriptType.slotType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptType.vs_aspects

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptType.vs_connectionColor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptType.vs_editor

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptType.vs_equals

- Kind: method
- Signature: (cls, a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptType", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "a", 
      "b"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptType.vs_fromString

- Kind: method
- Signature: (cls, str_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptType", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "str_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptType.vs_iconConnected

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptType.vs_iconDisconnected

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptType.vs_name

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptType.vs_pyType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.VScriptType.vs_toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "visual_script.type.VScriptType", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/visual_script/type.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### visual_script.type.getmembers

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

### visual_script.type.viewitems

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

### visual_script.type.viewvalues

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
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### visual_script.type.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/patched_future.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- visual_script.type.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.type.AllowVScriptStruct — INHERITS → __builtin__.type (Runtime class __bases__)
- visual_script.type.EDITOR_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.type.Enumeration — DECLARES_METHOD → visual_script.type.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- visual_script.type.Enumeration — DECLARES_METHOD → visual_script.type.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- visual_script.type.Enumeration — DECLARES_METHOD → visual_script.type.Enumeration.all (Runtime class dictionary)
- visual_script.type.Enumeration — DECLARES_METHOD → visual_script.type.Enumeration.inject (Runtime class dictionary)
- visual_script.type.Enumeration — DECLARES_METHOD → visual_script.type.Enumeration.keys (Runtime class dictionary)
- visual_script.type.Enumeration — DECLARES_METHOD → visual_script.type.Enumeration.lookup (Runtime class dictionary)
- visual_script.type.Enumeration — DECLARES_METHOD → visual_script.type.Enumeration.of (Runtime class dictionary)
- visual_script.type.Enumeration — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.type.IntEnum — INHERITS → __builtin__.int (Runtime class __bases__)
- visual_script.type.IntEnum — INHERITS → enum.Enum (Runtime class __bases__)
- visual_script.type.List — INHERITS → __builtin__.list (Runtime class __bases__)
- visual_script.type.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- visual_script.type.VScriptEnum — DECLARES_METHOD → visual_script.type.VScriptEnum._vs_collectEnumEntries (Runtime class dictionary)
- visual_script.type.VScriptEnum — DECLARES_METHOD → visual_script.type.VScriptEnum.slotType (Runtime class dictionary)
- visual_script.type.VScriptEnum — DECLARES_METHOD → visual_script.type.VScriptEnum.vs_aspects (Runtime class dictionary)
- visual_script.type.VScriptEnum — DECLARES_METHOD → visual_script.type.VScriptEnum.vs_enum (Runtime class dictionary)
- visual_script.type.VScriptEnum — DECLARES_METHOD → visual_script.type.VScriptEnum.vs_name (Runtime class dictionary)
- visual_script.type.VScriptEnum — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.type.VScriptStructField — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.type.VScriptStruct — DECLARES_METHOD → visual_script.type.VScriptStruct.slotType (Runtime class dictionary)
- visual_script.type.VScriptStruct — DECLARES_METHOD → visual_script.type.VScriptStruct.vs_aspects (Runtime class dictionary)
- visual_script.type.VScriptStruct — DECLARES_METHOD → visual_script.type.VScriptStruct.vs_module (Runtime class dictionary)
- visual_script.type.VScriptStruct — DECLARES_METHOD → visual_script.type.VScriptStruct.vs_name (Runtime class dictionary)
- visual_script.type.VScriptStruct — INHERITS → __builtin__.object (Runtime class __bases__)
- visual_script.type.VScriptType — DECLARES_METHOD → visual_script.type.VScriptType.slotType (Runtime class dictionary)
- visual_script.type.VScriptType — DECLARES_METHOD → visual_script.type.VScriptType.vs_aspects (Runtime class dictionary)
- visual_script.type.VScriptType — DECLARES_METHOD → visual_script.type.VScriptType.vs_connectionColor (Runtime class dictionary)
- visual_script.type.VScriptType — DECLARES_METHOD → visual_script.type.VScriptType.vs_editor (Runtime class dictionary)
- visual_script.type.VScriptType — DECLARES_METHOD → visual_script.type.VScriptType.vs_equals (Runtime class dictionary)
- visual_script.type.VScriptType — DECLARES_METHOD → visual_script.type.VScriptType.vs_fromString (Runtime class dictionary)
- visual_script.type.VScriptType — DECLARES_METHOD → visual_script.type.VScriptType.vs_iconConnected (Runtime class dictionary)
- visual_script.type.VScriptType — DECLARES_METHOD → visual_script.type.VScriptType.vs_iconDisconnected (Runtime class dictionary)
- visual_script.type.VScriptType — DECLARES_METHOD → visual_script.type.VScriptType.vs_name (Runtime class dictionary)
- visual_script.type.VScriptType — DECLARES_METHOD → visual_script.type.VScriptType.vs_pyType (Runtime class dictionary)
- visual_script.type.VScriptType — DECLARES_METHOD → visual_script.type.VScriptType.vs_toString (Runtime class dictionary)
- visual_script.type.VScriptType — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:06Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 39 relationships.
