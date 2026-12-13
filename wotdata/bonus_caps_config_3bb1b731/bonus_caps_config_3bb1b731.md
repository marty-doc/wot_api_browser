# bonus_caps_config runtime API

- Module: bonus_caps_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:07Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### bonus_caps_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ALLOWED_ARENA_BONUS_TYPE_CAPS", 
    "ARENA_BONUS_TYPE_NAMES", 
    "Dict", 
    "FrozenSet", 
    "Optional", 
    "ResMgr", 
    "SoftException", 
    "_CONFIG_FILE", 
    "_XML_NAMESPACE", 
    "_readArenaTypes", 
    "_readBonuses", 
    "absolute_import", 
    "readConfig", 
    "viewitems"
  ]
}

### bonus_caps_config.Dict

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

### bonus_caps_config.FrozenSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### bonus_caps_config.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### bonus_caps_config.ResMgr.addToCache

- Kind: method
- Signature: (ftPath, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bonus_caps_config.ResMgr"
}

### bonus_caps_config.ResMgr.findFirstPathOccurrence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bonus_caps_config.ResMgr"
}

### bonus_caps_config.ResMgr.isInCache

- Kind: method
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bonus_caps_config.ResMgr"
}

### bonus_caps_config.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bonus_caps_config.ResMgr"
}

### bonus_caps_config.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "bonus_caps_config.ResMgr"
}

### bonus_caps_config.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### bonus_caps_config._CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### bonus_caps_config._XML_NAMESPACE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### bonus_caps_config._readArenaTypes

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bonus_caps_config._readBonuses

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bonus_caps_config.readConfig

- Kind: function
- Signature: (verbose=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### bonus_caps_config.viewitems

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

- bonus_caps_config.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- bonus_caps_config.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- bonus_caps_config.FrozenSet — INHERITS → __builtin__.frozenset (Runtime class __bases__)
- bonus_caps_config.FrozenSet — INHERITS → typing.AbstractSet (Runtime class __bases__)
- bonus_caps_config.ResMgr — DECLARES_METHOD → bonus_caps_config.ResMgr.addToCache (Runtime class dictionary)
- bonus_caps_config.ResMgr — DECLARES_METHOD → bonus_caps_config.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- bonus_caps_config.ResMgr — DECLARES_METHOD → bonus_caps_config.ResMgr.isInCache (Runtime class dictionary)
- bonus_caps_config.ResMgr — DECLARES_METHOD → bonus_caps_config.ResMgr.openSection (Runtime class dictionary)
- bonus_caps_config.ResMgr — DECLARES_METHOD → bonus_caps_config.ResMgr.purge (Runtime class dictionary)
- bonus_caps_config.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- bonus_caps_config.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:19Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 11 relationships.
