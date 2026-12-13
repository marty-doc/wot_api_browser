# resource_well.helpers.server_settings runtime API

- Module: resource_well.helpers.server_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:44Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### resource_well.helpers.server_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "List", 
    "ResourceWellConfig", 
    "RewardConfig", 
    "Tuple", 
    "_ResourceConfig", 
    "_logger", 
    "absolute_import", 
    "iteritems", 
    "logging", 
    "makeTupleByDict", 
    "namedtuple", 
    "str"
  ]
}

### resource_well.helpers.server_settings.List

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

### resource_well.helpers.server_settings.ResourceWellConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ResourceWellConfig__packRewardsConfigs", 
    "defaults", 
    "getParentRewardID", 
    "getRewardConfig", 
    "getSortedRewardsByOrder", 
    "replace"
  ], 
  "bases": [
    "resource_well.helpers.server_settings._ResourceWellConfig"
  ]
}

### resource_well.helpers.server_settings.ResourceWellConfig._ResourceWellConfig__packRewardsConfigs

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.ResourceWellConfig"
}

### resource_well.helpers.server_settings.ResourceWellConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.ResourceWellConfig"
}

### resource_well.helpers.server_settings.ResourceWellConfig.getParentRewardID

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.ResourceWellConfig"
}

### resource_well.helpers.server_settings.ResourceWellConfig.getRewardConfig

- Kind: method
- Signature: (self, rewardID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.ResourceWellConfig"
}

### resource_well.helpers.server_settings.ResourceWellConfig.getSortedRewardsByOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.ResourceWellConfig"
}

### resource_well.helpers.server_settings.ResourceWellConfig.replace

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.ResourceWellConfig"
}

### resource_well.helpers.server_settings.RewardConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_RewardConfig__packResourceConfigs", 
    "defaults"
  ], 
  "bases": [
    "resource_well.helpers.server_settings.RewardConfig"
  ]
}

### resource_well.helpers.server_settings.RewardConfig._RewardConfig__packResourceConfigs

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.RewardConfig"
}

### resource_well.helpers.server_settings.RewardConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.RewardConfig"
}

### resource_well.helpers.server_settings.Tuple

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
    "__builtin__.tuple"
  ]
}

### resource_well.helpers.server_settings._ResourceConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "defaults"
  ], 
  "bases": [
    "resource_well.helpers.server_settings._ResourceConfig"
  ]
}

### resource_well.helpers.server_settings._ResourceConfig.defaults

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings._ResourceConfig"
}

### resource_well.helpers.server_settings._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### resource_well.helpers.server_settings.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.helpers.server_settings.makeTupleByDict

- Kind: function
- Signature: (ntClass, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.helpers.server_settings.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.helpers.server_settings.str

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "format_map", 
    "index", 
    "isidentifier", 
    "isprintable", 
    "join", 
    "maketrans", 
    "no_convert_msg", 
    "partition", 
    "replace", 
    "rfind", 
    "rpartition", 
    "rsplit", 
    "split", 
    "splitlines", 
    "startswith", 
    "translate", 
    "unorderable_err"
  ], 
  "bases": [
    "__builtin__.unicode"
  ]
}

### resource_well.helpers.server_settings.str.decode

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.encode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.endswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.find

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.format_map

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.index

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.isidentifier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.isprintable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.join

- Kind: method
- Signature: (self, iterable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.maketrans

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.partition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.rfind

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.rpartition

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.rsplit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.split

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.splitlines

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.startswith

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

### resource_well.helpers.server_settings.str.translate

- Kind: method
- Signature: (self, table)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.helpers.server_settings.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- resource_well.helpers.server_settings.List — INHERITS → __builtin__.list (Runtime class __bases__)
- resource_well.helpers.server_settings.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- resource_well.helpers.server_settings.ResourceWellConfig — DECLARES_METHOD → resource_well.helpers.server_settings.ResourceWellConfig._ResourceWellConfig__packRewardsConfigs (Runtime class dictionary)
- resource_well.helpers.server_settings.ResourceWellConfig — DECLARES_METHOD → resource_well.helpers.server_settings.ResourceWellConfig.defaults (Runtime class dictionary)
- resource_well.helpers.server_settings.ResourceWellConfig — DECLARES_METHOD → resource_well.helpers.server_settings.ResourceWellConfig.getParentRewardID (Runtime class dictionary)
- resource_well.helpers.server_settings.ResourceWellConfig — DECLARES_METHOD → resource_well.helpers.server_settings.ResourceWellConfig.getRewardConfig (Runtime class dictionary)
- resource_well.helpers.server_settings.ResourceWellConfig — DECLARES_METHOD → resource_well.helpers.server_settings.ResourceWellConfig.getSortedRewardsByOrder (Runtime class dictionary)
- resource_well.helpers.server_settings.ResourceWellConfig — DECLARES_METHOD → resource_well.helpers.server_settings.ResourceWellConfig.replace (Runtime class dictionary)
- resource_well.helpers.server_settings.ResourceWellConfig — INHERITS → resource_well.helpers.server_settings._ResourceWellConfig (Runtime class __bases__)
- resource_well.helpers.server_settings.RewardConfig — DECLARES_METHOD → resource_well.helpers.server_settings.RewardConfig._RewardConfig__packResourceConfigs (Runtime class dictionary)
- resource_well.helpers.server_settings.RewardConfig — DECLARES_METHOD → resource_well.helpers.server_settings.RewardConfig.defaults (Runtime class dictionary)
- resource_well.helpers.server_settings.RewardConfig — INHERITS → resource_well.helpers.server_settings.RewardConfig (Runtime class __bases__)
- resource_well.helpers.server_settings.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- resource_well.helpers.server_settings._ResourceConfig — DECLARES_METHOD → resource_well.helpers.server_settings._ResourceConfig.defaults (Runtime class dictionary)
- resource_well.helpers.server_settings._ResourceConfig — INHERITS → resource_well.helpers.server_settings._ResourceConfig (Runtime class __bases__)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.decode (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.encode (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.endswith (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.find (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.format_map (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.index (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.isidentifier (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.isprintable (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.join (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.maketrans (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.partition (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.replace (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.rfind (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.rpartition (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.rsplit (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.split (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.splitlines (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.startswith (Runtime class dictionary)
- resource_well.helpers.server_settings.str — DECLARES_METHOD → resource_well.helpers.server_settings.str.translate (Runtime class dictionary)
- resource_well.helpers.server_settings.str — INHERITS → __builtin__.unicode (Runtime class __bases__)
- resource_well.helpers.server_settings — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- resource_well.helpers.server_settings — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:44Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 37 relationships.
