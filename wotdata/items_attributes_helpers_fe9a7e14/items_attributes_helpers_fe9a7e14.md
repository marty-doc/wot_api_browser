# items.attributes_helpers runtime API

- Module: items.attributes_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:48Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### items.attributes_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "ALLOWED_ATTRS", 
    "ALLOWED_ATTR_PREFIXES", 
    "ALLOWED_DYNAMIC_ATTRS", 
    "ALLOWED_STATIC_ATTRS", 
    "AUTOSHOOT_ATTR_PREFIX", 
    "AUTOSHOOT_DYNAMIC_ATTRS", 
    "AggregatedCollectorHelper", 
    "DESCR_MODIFY_ATTR_PREFIX", 
    "DYNAMIC_ATTR_PREFIX", 
    "DescrModifyAttrsCheker", 
    "Dict", 
    "Iterable", 
    "List", 
    "MODIFIER_FILTER_TYPE", 
    "MODIFIER_TYPE", 
    "STATIC_ATTR_PREFIX", 
    "SingleCollectorHelper", 
    "TYPE_CHECKING", 
    "Tuple", 
    "_parseAttrName", 
    "_xml", 
    "absolute_import", 
    "intern", 
    "isclose", 
    "iteritems", 
    "onCollectAttributes", 
    "readModifiers"
  ]
}

### items.attributes_helpers.AUTOSHOOT_ATTR_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.attributes_helpers.AggregatedCollectorHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_APPLIERS", 
    "_EMPTY_CHECKER", 
    "_MERGERS", 
    "collect", 
    "isEmpty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.attributes_helpers.AggregatedCollectorHelper.collect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.attributes_helpers.AggregatedCollectorHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "total", 
      "modifiersList", 
      "attrPrefix", 
      "filter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/attributes_helpers.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.attributes_helpers.AggregatedCollectorHelper.isEmpty

- Kind: method
- Signature: (opType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.attributes_helpers.AggregatedCollectorHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "opType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/attributes_helpers.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.attributes_helpers.DESCR_MODIFY_ATTR_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.attributes_helpers.DYNAMIC_ATTR_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.attributes_helpers.DescrModifyAttrsCheker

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

### items.attributes_helpers.Dict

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

### items.attributes_helpers.Iterable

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

### items.attributes_helpers.List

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

### items.attributes_helpers.MODIFIER_FILTER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMMON", 
    "DEFAULT", 
    "SIEGE"
  ], 
  "bases": []
}

### items.attributes_helpers.MODIFIER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ADD", 
    "MUL", 
    "SET"
  ], 
  "bases": []
}

### items.attributes_helpers.STATIC_ATTR_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.attributes_helpers.SingleCollectorHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_APPLIERS", 
    "_EMPTY_CHECKER", 
    "collect", 
    "isEmpty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.attributes_helpers.SingleCollectorHelper.collect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.attributes_helpers.SingleCollectorHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "total", 
      "modifiersList", 
      "attrPrefix", 
      "filter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/attributes_helpers.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.attributes_helpers.SingleCollectorHelper.isEmpty

- Kind: method
- Signature: (opType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.attributes_helpers.SingleCollectorHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "opType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/attributes_helpers.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.attributes_helpers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.attributes_helpers.Tuple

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

### items.attributes_helpers._parseAttrName

- Kind: function
- Signature: (complexName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "complexName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/attributes_helpers.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.attributes_helpers.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "intern(string) -> string\n\n``Intern'' the given string.  This enters the string in the (global)\ntable of interned strings whose purpose is to speed up dictionary lookups.\nReturn the string itself or the previously interned string object with the\nsame value.", 
    "kind": "native_callable"
  }
}

### items.attributes_helpers.isclose

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "a", 
      "b", 
      "rel_tol", 
      "abs_tol"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1e-09", 
      "0.0"
    ], 
    "filename": "scripts/common/items/attributes_helpers.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.attributes_helpers.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### items.attributes_helpers.onCollectAttributes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "total", 
      "modifiersList", 
      "attrPrefix", 
      "asAggregated", 
      "filter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/attributes_helpers.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.attributes_helpers.readModifiers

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/attributes_helpers.py", 
    "first_line": 167, 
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

- items.attributes_helpers.AggregatedCollectorHelper — DECLARES_METHOD → items.attributes_helpers.AggregatedCollectorHelper.collect (Runtime class dictionary)
- items.attributes_helpers.AggregatedCollectorHelper — DECLARES_METHOD → items.attributes_helpers.AggregatedCollectorHelper.isEmpty (Runtime class dictionary)
- items.attributes_helpers.AggregatedCollectorHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- items.attributes_helpers.DescrModifyAttrsCheker — INHERITS → __builtin__.object (Runtime class __bases__)
- items.attributes_helpers.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.attributes_helpers.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.attributes_helpers.Iterable — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- items.attributes_helpers.Iterable — INHERITS → typing.Generic (Runtime class __bases__)
- items.attributes_helpers.List — INHERITS → __builtin__.list (Runtime class __bases__)
- items.attributes_helpers.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- items.attributes_helpers.SingleCollectorHelper — DECLARES_METHOD → items.attributes_helpers.SingleCollectorHelper.collect (Runtime class dictionary)
- items.attributes_helpers.SingleCollectorHelper — DECLARES_METHOD → items.attributes_helpers.SingleCollectorHelper.isEmpty (Runtime class dictionary)
- items.attributes_helpers.SingleCollectorHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- items.attributes_helpers.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.attributes_helpers — IMPORTS → items._xml (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:48Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 15 relationships.
