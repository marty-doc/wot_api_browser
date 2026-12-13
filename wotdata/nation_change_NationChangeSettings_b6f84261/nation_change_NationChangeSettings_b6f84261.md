# nation_change.NationChangeSettings runtime API

- Module: nation_change.NationChangeSettings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:41Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### nation_change.NationChangeSettings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "Dict", 
    "Iterable", 
    "List", 
    "NationChangeSettings", 
    "NationGroup", 
    "ResMgr", 
    "_xml", 
    "absolute_import", 
    "viewvalues"
  ]
}

### nation_change.NationChangeSettings.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### nation_change.NationChangeSettings.Iterable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### nation_change.NationChangeSettings.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### nation_change.NationChangeSettings.NationChangeSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_NationChangeSettings__readSettings", 
    "findVehicleGroup", 
    "getGroupById", 
    "iterGroups"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### nation_change.NationChangeSettings.NationChangeSettings._NationChangeSettings__readSettings

- Kind: method
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change.NationChangeSettings.NationChangeSettings"
}

### nation_change.NationChangeSettings.NationChangeSettings.findVehicleGroup

- Kind: method
- Signature: (self, vehicleTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change.NationChangeSettings.NationChangeSettings"
}

### nation_change.NationChangeSettings.NationChangeSettings.getGroupById

- Kind: method
- Signature: (self, groupId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change.NationChangeSettings.NationChangeSettings"
}

### nation_change.NationChangeSettings.NationChangeSettings.iterGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change.NationChangeSettings.NationChangeSettings"
}

### nation_change.NationChangeSettings.NationGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ID", 
    "tankList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### nation_change.NationChangeSettings.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### nation_change.NationChangeSettings.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change.NationChangeSettings.ResMgr"
}

### nation_change.NationChangeSettings.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "nation_change.NationChangeSettings.ResMgr"
}

### nation_change.NationChangeSettings.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- nation_change.NationChangeSettings.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- nation_change.NationChangeSettings.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- nation_change.NationChangeSettings.Iterable — INHERITS → _abcoll.Iterable (Runtime class __bases__)
- nation_change.NationChangeSettings.Iterable — INHERITS → typing.Generic (Runtime class __bases__)
- nation_change.NationChangeSettings.List — INHERITS → __builtin__.list (Runtime class __bases__)
- nation_change.NationChangeSettings.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- nation_change.NationChangeSettings.NationChangeSettings — DECLARES_METHOD → nation_change.NationChangeSettings.NationChangeSettings._NationChangeSettings__readSettings (Runtime class dictionary)
- nation_change.NationChangeSettings.NationChangeSettings — DECLARES_METHOD → nation_change.NationChangeSettings.NationChangeSettings.findVehicleGroup (Runtime class dictionary)
- nation_change.NationChangeSettings.NationChangeSettings — DECLARES_METHOD → nation_change.NationChangeSettings.NationChangeSettings.getGroupById (Runtime class dictionary)
- nation_change.NationChangeSettings.NationChangeSettings — DECLARES_METHOD → nation_change.NationChangeSettings.NationChangeSettings.iterGroups (Runtime class dictionary)
- nation_change.NationChangeSettings.NationChangeSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- nation_change.NationChangeSettings.NationGroup — INHERITS → __builtin__.object (Runtime class __bases__)
- nation_change.NationChangeSettings.ResMgr — DECLARES_METHOD → nation_change.NationChangeSettings.ResMgr.openSection (Runtime class dictionary)
- nation_change.NationChangeSettings.ResMgr — DECLARES_METHOD → nation_change.NationChangeSettings.ResMgr.purge (Runtime class dictionary)
- nation_change.NationChangeSettings.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- nation_change.NationChangeSettings — IMPORTS → items._xml (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:41Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 16 relationships.
