# items.abilities_manager runtime API

- Module: items.abilities_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:43Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### items.abilities_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AbilitiesManager", 
    "LOG_DEBUG_DEV", 
    "PerksMaxLevelConfig", 
    "_AbilityRecord", 
    "absolute_import", 
    "add", 
    "defaultdict", 
    "namedtuple", 
    "perks", 
    "typing", 
    "viewitems"
  ]
}

### items.abilities_manager.AbilitiesManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DEFAULT_PRIORITY", 
    "addBuild", 
    "destroy", 
    "getPerkLevelByVehicle", 
    "getPerksByVehicle", 
    "getPerksListByVehicle", 
    "getScopesNames", 
    "modifyBuild", 
    "removePerksByVehicle", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.abilities_manager.AbilitiesManager.addBuild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.abilities_manager.AbilitiesManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "scopeName", 
      "perksDict", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "99"
    ], 
    "filename": "scripts/common/items/abilities_manager.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.abilities_manager.AbilitiesManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.abilities_manager.AbilitiesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/abilities_manager.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.abilities_manager.AbilitiesManager.getPerkLevelByVehicle

- Kind: method
- Signature: (self, vehInvID, scopeName, perkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.abilities_manager.AbilitiesManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "scopeName", 
      "perkID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/abilities_manager.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.abilities_manager.AbilitiesManager.getPerksByVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.abilities_manager.AbilitiesManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "perksMaxLevelConfig"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/abilities_manager.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.abilities_manager.AbilitiesManager.getPerksListByVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.abilities_manager.AbilitiesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/abilities_manager.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.abilities_manager.AbilitiesManager.getScopesNames

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.abilities_manager.AbilitiesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/abilities_manager.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.abilities_manager.AbilitiesManager.modifyBuild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.abilities_manager.AbilitiesManager", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "scopeName", 
      "modDict", 
      "operator"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/items/abilities_manager.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.abilities_manager.AbilitiesManager.removePerksByVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.abilities_manager.AbilitiesManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/abilities_manager.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.abilities_manager.AbilitiesManager.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.abilities_manager.AbilitiesManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/abilities_manager.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.abilities_manager.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.abilities_manager.PerksMaxLevelConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getMaxPerkLevelFromConfig", 
    "getMaxPerkLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.abilities_manager.PerksMaxLevelConfig._getMaxPerkLevelFromConfig

- Kind: method
- Signature: (self, config, perkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.abilities_manager.PerksMaxLevelConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "perkID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/abilities_manager.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.abilities_manager.PerksMaxLevelConfig.getMaxPerkLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.abilities_manager.PerksMaxLevelConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "perkID", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/abilities_manager.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.abilities_manager._AbilityRecord

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_AbilityRecord(name, perks)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "name", 
    "perks"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### items.abilities_manager._AbilityRecord._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.abilities_manager._AbilityRecord", 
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

### items.abilities_manager._AbilityRecord._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _AbilityRecord object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "items.abilities_manager._AbilityRecord", 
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

### items.abilities_manager._AbilityRecord._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _AbilityRecord object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "items.abilities_manager._AbilityRecord", 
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

### items.abilities_manager._AbilityRecord.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.abilities_manager._AbilityRecord"
}

### items.abilities_manager._AbilityRecord.perks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.abilities_manager._AbilityRecord"
}

### items.abilities_manager.add

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

add(a, b) -- Same as a + b.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "add(a, b) -- Same as a + b.", 
    "kind": "native_callable"
  }
}

### items.abilities_manager.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### items.abilities_manager.namedtuple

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

### items.abilities_manager.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.abilities_manager.AbilitiesManager — DECLARES_METHOD → items.abilities_manager.AbilitiesManager.addBuild (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager — DECLARES_METHOD → items.abilities_manager.AbilitiesManager.destroy (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager — DECLARES_METHOD → items.abilities_manager.AbilitiesManager.getPerkLevelByVehicle (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager — DECLARES_METHOD → items.abilities_manager.AbilitiesManager.getPerksByVehicle (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager — DECLARES_METHOD → items.abilities_manager.AbilitiesManager.getPerksListByVehicle (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager — DECLARES_METHOD → items.abilities_manager.AbilitiesManager.getScopesNames (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager — DECLARES_METHOD → items.abilities_manager.AbilitiesManager.modifyBuild (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager — DECLARES_METHOD → items.abilities_manager.AbilitiesManager.removePerksByVehicle (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager — DECLARES_METHOD → items.abilities_manager.AbilitiesManager.reset (Runtime class dictionary)
- items.abilities_manager.AbilitiesManager — INHERITS → __builtin__.object (Runtime class __bases__)
- items.abilities_manager.PerksMaxLevelConfig — DECLARES_METHOD → items.abilities_manager.PerksMaxLevelConfig._getMaxPerkLevelFromConfig (Runtime class dictionary)
- items.abilities_manager.PerksMaxLevelConfig — DECLARES_METHOD → items.abilities_manager.PerksMaxLevelConfig.getMaxPerkLevel (Runtime class dictionary)
- items.abilities_manager.PerksMaxLevelConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- items.abilities_manager._AbilityRecord — DECLARES_METHOD → items.abilities_manager._AbilityRecord._asdict (Runtime class dictionary)
- items.abilities_manager._AbilityRecord — DECLARES_METHOD → items.abilities_manager._AbilityRecord._make (Runtime class dictionary)
- items.abilities_manager._AbilityRecord — DECLARES_METHOD → items.abilities_manager._AbilityRecord._replace (Runtime class dictionary)
- items.abilities_manager._AbilityRecord — DECLARES_PROPERTY → items.abilities_manager._AbilityRecord.name (Runtime property descriptor)
- items.abilities_manager._AbilityRecord — DECLARES_PROPERTY → items.abilities_manager._AbilityRecord.perks (Runtime property descriptor)
- items.abilities_manager._AbilityRecord — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.abilities_manager.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.abilities_manager — IMPORTS → items.perks (Runtime module namespace reference)
- items.abilities_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:43Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 22 relationships.
