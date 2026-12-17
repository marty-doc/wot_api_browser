# resource_helper runtime API

- Module: resource_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:46Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### resource_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "LOG_CURRENT_EXCEPTION", 
    "RESOURCE_ITEM_TYPE", 
    "ResMgr", 
    "ResourceCtx", 
    "ResourceError", 
    "ResourceItem", 
    "SoftException", 
    "_ITEM_VALUE_READERS", 
    "_readItemType", 
    "absolute_import", 
    "basestring", 
    "contextmanager", 
    "getIterator", 
    "getRoot", 
    "getSubSection", 
    "importlib", 
    "inspect", 
    "namedtuple", 
    "purgeResource", 
    "readBoolItem", 
    "readClassItem", 
    "readDict", 
    "readFloatItem", 
    "readIntItem", 
    "readItem", 
    "readItemAttr", 
    "readItemName", 
    "readList", 
    "readSeqPairs", 
    "readStringItem", 
    "readVector2Item", 
    "readVector3Item", 
    "readVector4Item", 
    "root_generator", 
    "root_iterator"
  ]
}

### resource_helper.LOG_CURRENT_EXCEPTION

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

### resource_helper.RESOURCE_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BOOL", 
    "CLASS", 
    "DICT", 
    "FLOAT", 
    "INTEGER", 
    "LIST", 
    "SEQ_PAIRS", 
    "STRING", 
    "URL", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_helper.ResourceCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "next", 
    "prev"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_helper.ResourceCtx.next

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_helper.ResourceCtx", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.ResourceCtx.prev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_helper.ResourceCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.ResourceError

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### resource_helper.ResourceItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_Item(type, name, value)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "type", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### resource_helper.ResourceItem._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_helper.ResourceItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.ResourceItem._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _Item object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "resource_helper.ResourceItem", 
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

### resource_helper.ResourceItem._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _Item object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "resource_helper.ResourceItem", 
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

### resource_helper.ResourceItem.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_helper.ResourceItem"
}

### resource_helper.ResourceItem.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_helper.ResourceItem"
}

### resource_helper.ResourceItem.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "resource_helper.ResourceItem"
}

### resource_helper.SoftException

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

### resource_helper._readItemType

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "keys"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.basestring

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

### resource_helper.contextmanager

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
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.getIterator

- Kind: function
- Signature: (xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.getRoot

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "filePath", 
      "msg", 
      "safe"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.getSubSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "ctx", 
      "section", 
      "name", 
      "safe"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_helper.purgeResource

- Kind: function
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.readBoolItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "nameFromSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.readClassItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "nameFromSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.readDict

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "valueName", 
      "nameFromSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "value", 
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.readFloatItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "nameFromSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.readIntItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "nameFromSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.readItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "ctx", 
      "section", 
      "name", 
      "nameFromSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "item", 
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.readItemAttr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "attr", 
      "default", 
      "keys"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.readItemName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "keys", 
      "nameFromSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.readList

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "valueName", 
      "nameFromSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "value", 
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.readSeqPairs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "valueName", 
      "nameFromSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "value", 
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.readStringItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "nameFromSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.readVector2Item

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "nameFromSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.readVector3Item

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "nameFromSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.readVector4Item

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "nameFromSection"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### resource_helper.root_generator

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### resource_helper.root_iterator

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "filePath", 
      "customReaders", 
      "nameFromSection"
    ], 
    "code_flags": 16483, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/resource_helper.py", 
    "first_line": 137, 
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

- resource_helper.RESOURCE_ITEM_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_helper.ResourceCtx — DECLARES_METHOD → resource_helper.ResourceCtx.next (Runtime class dictionary)
- resource_helper.ResourceCtx — DECLARES_METHOD → resource_helper.ResourceCtx.prev (Runtime class dictionary)
- resource_helper.ResourceCtx — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_helper.ResourceError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- resource_helper.ResourceItem — DECLARES_METHOD → resource_helper.ResourceItem._asdict (Runtime class dictionary)
- resource_helper.ResourceItem — DECLARES_METHOD → resource_helper.ResourceItem._make (Runtime class dictionary)
- resource_helper.ResourceItem — DECLARES_METHOD → resource_helper.ResourceItem._replace (Runtime class dictionary)
- resource_helper.ResourceItem — DECLARES_PROPERTY → resource_helper.ResourceItem.name (Runtime property descriptor)
- resource_helper.ResourceItem — DECLARES_PROPERTY → resource_helper.ResourceItem.type (Runtime property descriptor)
- resource_helper.ResourceItem — DECLARES_PROPERTY → resource_helper.ResourceItem.value (Runtime property descriptor)
- resource_helper.ResourceItem — INHERITS → __builtin__.tuple (Runtime class __bases__)
- resource_helper.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- resource_helper.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_helper — IMPORTS → ResMgr (Runtime module namespace reference)
- resource_helper — IMPORTS → importlib (Runtime module namespace reference)
- resource_helper — IMPORTS → inspect (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:46Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 17 relationships.
