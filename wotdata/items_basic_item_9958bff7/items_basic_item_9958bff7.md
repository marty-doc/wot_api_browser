# items.basic_item runtime API

- Module: items.basic_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:50Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### items.basic_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BasicItem", 
    "ITEM_TYPE_NAMES", 
    "_LONG_DESCR_PROPERTY", 
    "_SHORT_DESCR_PROPERTY", 
    "absolute_import", 
    "component_constants", 
    "legacy_stuff", 
    "shared_components"
  ]
}

### items.basic_item.BasicItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_getDescription", 
    "compactDescr", 
    "copy", 
    "description", 
    "i18n", 
    "id", 
    "itemTypeName", 
    "longDescriptionSpecial", 
    "name", 
    "shortDescriptionSpecial", 
    "shortUserString", 
    "tags", 
    "typeID", 
    "userString"
  ], 
  "bases": [
    "items.components.legacy_stuff.NoLegacyStuff"
  ]
}

### items.basic_item.BasicItem._getDescription

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.basic_item.BasicItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/basic_item.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.basic_item.BasicItem.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.basic_item.BasicItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/basic_item.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.basic_item.BasicItem.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.basic_item.BasicItem"
}

### items.basic_item.BasicItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.basic_item.BasicItem"
}

### items.basic_item.BasicItem.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.basic_item.BasicItem"
}

### items.basic_item.BasicItem.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.basic_item.BasicItem"
}

### items.basic_item.BasicItem.shortUserString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.basic_item.BasicItem"
}

### items.basic_item.BasicItem.userString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.basic_item.BasicItem"
}

### items.basic_item._LONG_DESCR_PROPERTY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.basic_item._SHORT_DESCR_PROPERTY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.basic_item.BasicItem — DECLARES_METHOD → items.basic_item.BasicItem._getDescription (Runtime class dictionary)
- items.basic_item.BasicItem — DECLARES_METHOD → items.basic_item.BasicItem.copy (Runtime class dictionary)
- items.basic_item.BasicItem — DECLARES_PROPERTY → items.basic_item.BasicItem.description (Runtime property descriptor)
- items.basic_item.BasicItem — DECLARES_PROPERTY → items.basic_item.BasicItem.itemTypeName (Runtime property descriptor)
- items.basic_item.BasicItem — DECLARES_PROPERTY → items.basic_item.BasicItem.longDescriptionSpecial (Runtime property descriptor)
- items.basic_item.BasicItem — DECLARES_PROPERTY → items.basic_item.BasicItem.shortDescriptionSpecial (Runtime property descriptor)
- items.basic_item.BasicItem — DECLARES_PROPERTY → items.basic_item.BasicItem.shortUserString (Runtime property descriptor)
- items.basic_item.BasicItem — DECLARES_PROPERTY → items.basic_item.BasicItem.userString (Runtime property descriptor)
- items.basic_item.BasicItem — INHERITS → items.components.legacy_stuff.NoLegacyStuff (Runtime class __bases__)
- items.basic_item — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- items.basic_item — IMPORTS → items.components.legacy_stuff (Runtime module namespace reference)
- items.basic_item — IMPORTS → items.components.shared_components (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:50Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 12 relationships.
