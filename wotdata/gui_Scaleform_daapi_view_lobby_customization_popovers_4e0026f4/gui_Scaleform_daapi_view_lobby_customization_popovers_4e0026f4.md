# gui.Scaleform.daapi.view.lobby.customization.popovers runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.popovers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:30:46Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.popovers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "C11nPopoverItemData", 
    "ItemsGroupVO", 
    "TYPES_ORDER", 
    "absolute_import", 
    "custom_popover", 
    "editable_style_popover", 
    "namedtuple", 
    "orderKey", 
    "progressive_style_popover", 
    "style_popover"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.C11nPopoverItemData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "isBase", 
    "isFromInventory", 
    "isRemovable", 
    "isRemoved", 
    "item", 
    "season", 
    "slotsIds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ItemsGroupVO(userName, titleLabel, isTitle)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isTitle", 
    "titleLabel", 
    "userName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO", 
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

### gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ItemsGroupVO object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO", 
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

### gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ItemsGroupVO object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO", 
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

### gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO.isTitle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO.titleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO"
}

### gui.Scaleform.daapi.view.lobby.customization.popovers.namedtuple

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

### gui.Scaleform.daapi.view.lobby.customization.popovers.orderKey

- Kind: function
- Signature: (itemData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/popovers/__init__.py", 
    "first_line": 23, 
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

- gui.Scaleform.daapi.view.lobby.customization.popovers.C11nPopoverItemData — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO.isTitle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO.titleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.popovers.ItemsGroupVO — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.popovers — IMPORTS → gui.Scaleform.daapi.view.lobby.customization.popovers.custom_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers — IMPORTS → gui.Scaleform.daapi.view.lobby.customization.popovers.editable_style_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers — IMPORTS → gui.Scaleform.daapi.view.lobby.customization.popovers.progressive_style_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.popovers — IMPORTS → gui.Scaleform.daapi.view.lobby.customization.popovers.style_popover (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:30:46Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 12 relationships.
