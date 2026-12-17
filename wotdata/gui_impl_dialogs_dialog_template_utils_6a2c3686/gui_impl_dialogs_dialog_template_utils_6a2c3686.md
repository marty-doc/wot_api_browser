# gui.impl.dialogs.dialog_template_utils runtime API

- Module: gui.impl.dialogs.dialog_template_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:14Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.dialog_template_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CURRENCIES_CONSTANTS", 
    "IGuiLoader", 
    "PyResAccessor", 
    "absolute_import", 
    "backport", 
    "checkDialogTemplateIsOpened", 
    "closeDialogTemplate", 
    "constants", 
    "dependency", 
    "findDialogTemplatesByUniqueID", 
    "getCurrencyTooltipAlias", 
    "long", 
    "toString", 
    "typing"
  ]
}

### gui.impl.dialogs.dialog_template_utils.CURRENCIES_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BPBIT", 
    "BPCOIN", 
    "BPCOIN_COLOR", 
    "BPCOIN_INDEX", 
    "BRCOIN", 
    "CREDITS", 
    "CREDITS_COLOR", 
    "CREDITS_INDEX", 
    "CRYSTAL", 
    "CRYSTAL_COLOR", 
    "CRYSTAL_INDEX", 
    "EQUIP_COIN", 
    "EQUIP_COIN_COLOR", 
    "EQUIP_COIN_INDEX", 
    "ERROR", 
    "EVENT_COIN", 
    "EVENT_COIN_COLOR", 
    "EVENT_COIN_INDEX", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG_COLOR", 
    "GOLD_COLOR", 
    "GOLD_INDEX", 
    "SINGAPORE_ALTERNATIVE_CURRENCIES_SET", 
    "WDR_COIN", 
    "WDR_COIN_COLOR", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.dialogs.dialog_template_utils.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

### gui.impl.dialogs.dialog_template_utils.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialog_template_utils.IGuiLoader"
}

### gui.impl.dialogs.dialog_template_utils.PyResAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "dyn", 
    "exists", 
    "isValid", 
    "items", 
    "keys", 
    "length", 
    "num", 
    "values"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.dyn

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dyn(*args, **kwargs)
Overloaded function.

1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Return the child node named `attr` (str) or indexed `attr` (int),
without raising if it doesn't exist - check the result's validity
(bool(node)) before using it.

2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Return the child node named/indexed `attr`, or `default` (or the
'invalid' node if `default` is None) when no such child exists.


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dyn(*args, **kwargs)\nOverloaded function.\n\n1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor\n\nReturn the child node named `attr` (str) or indexed `attr` (int),\nwithout raising if it doesn't exist - check the result's validity\n(bool(node)) before using it.\n\n2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object\n\nReturn the child node named/indexed `attr`, or `default` (or the\n'invalid' node if `default` is None) when no such child exists.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.exists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

exists(self: _wulf.ResAccessor) -> bool

Return True if this node has an actual resource attached (not just a folder).


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "exists(self: _wulf.ResAccessor) -> bool\n\nReturn True if this node has an actual resource attached (not just a folder).\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.isValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isValid(self: _wulf.ResAccessor) -> bool

Return True if this node is a valid, currently available resource (same as bool()).


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isValid(self: _wulf.ResAccessor) -> bool\n\nReturn True if this node is a valid, currently available resource (same as bool()).\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: _wulf.ResAccessor) -> list

Return a list of (name, ResAccessor) tuples for every currently
available direct child.


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "items(self: _wulf.ResAccessor) -> list\n\nReturn a list of (name, ResAccessor) tuples for every currently\navailable direct child.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keys(self: _wulf.ResAccessor) -> list

Return the list of this node's direct child names.


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "keys(self: _wulf.ResAccessor) -> list\n\nReturn the list of this node's direct child names.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.length

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

length(self: _wulf.ResAccessor) -> int

Return the number of direct children of this node (same as len()).


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "length(self: _wulf.ResAccessor) -> int\n\nReturn the number of direct children of this node (same as len()).\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.num

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

num(*args, **kwargs)
Overloaded function.

1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Alias for dyn(attr) - access a child whose name is a digit-prefixed
(e.g. numeric) key.

2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Alias for dyn(attr, default) - access a child whose name is a
digit-prefixed (e.g. numeric) key, with a fallback default.


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "num(*args, **kwargs)\nOverloaded function.\n\n1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor\n\nAlias for dyn(attr) - access a child whose name is a digit-prefixed\n(e.g. numeric) key.\n\n2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object\n\nAlias for dyn(attr, default) - access a child whose name is a\ndigit-prefixed (e.g. numeric) key, with a fallback default.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.dialog_template_utils.PyResAccessor.values

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

values(self: _wulf.ResAccessor) -> list

Return a list of ResAccessor for every currently available direct child.


Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.dialog_template_utils.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "values(self: _wulf.ResAccessor) -> list\n\nReturn a list of ResAccessor for every currently available direct child.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.dialogs.dialog_template_utils.checkDialogTemplateIsOpened

- Kind: function
- Signature: (uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "uniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_utils.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template_utils.closeDialogTemplate

- Kind: function
- Signature: (uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "uniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_utils.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template_utils.findDialogTemplatesByUniqueID

- Kind: function
- Signature: (uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "uniqueID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_utils.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template_utils.getCurrencyTooltipAlias

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_utils.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.dialogs.dialog_template_utils.long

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

### gui.impl.dialogs.dialog_template_utils.toString

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/dialog_template_utils.py", 
    "first_line": 17, 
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

- gui.impl.dialogs.dialog_template_utils.CURRENCIES_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template_utils.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader — DECLARES_METHOD → gui.impl.dialogs.dialog_template_utils.IGuiLoader.init (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template_utils.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template_utils.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template_utils.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template_utils.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template_utils.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template_utils.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template_utils.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template_utils.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader — DECLARES_PROPERTY → gui.impl.dialogs.dialog_template_utils.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.dialogs.dialog_template_utils.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.dialog_template_utils.PyResAccessor.dyn (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.dialog_template_utils.PyResAccessor.exists (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.dialog_template_utils.PyResAccessor.isValid (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.dialog_template_utils.PyResAccessor.items (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.dialog_template_utils.PyResAccessor.keys (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.dialog_template_utils.PyResAccessor.length (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.dialog_template_utils.PyResAccessor.num (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor — DECLARES_METHOD → gui.impl.dialogs.dialog_template_utils.PyResAccessor.values (Runtime class dictionary)
- gui.impl.dialogs.dialog_template_utils.PyResAccessor — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_utils.long — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialog_template_utils — IMPORTS → constants (Runtime module namespace reference)
- gui.impl.dialogs.dialog_template_utils — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.dialogs.dialog_template_utils — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.dialogs.dialog_template_utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:14Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 27 relationships.
