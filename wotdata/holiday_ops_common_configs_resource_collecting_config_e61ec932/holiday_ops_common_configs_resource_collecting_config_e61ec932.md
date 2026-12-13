# holiday_ops_common.configs.resource_collecting_config runtime API

- Module: holiday_ops_common.configs.resource_collecting_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:30Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### holiday_ops_common.configs.resource_collecting_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CollectingDescriptor", 
    "Dict", 
    "List", 
    "Optional", 
    "ResourceCollectingConfig", 
    "ResourceCollectingConsts", 
    "Union", 
    "absolute_import", 
    "lmap"
  ]
}

### holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getCollectingCooldown", 
    "getID", 
    "getResources", 
    "getSkippedDaysAmount"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getCollectingCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor"
}

### holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor"
}

### holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getResources

- Kind: method
- Signature: (self, skippedDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor"
}

### holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getSkippedDaysAmount

- Kind: method
- Signature: (lastCollectingDay, currentDay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor"
}

### holiday_ops_common.configs.resource_collecting_config.Dict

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

### holiday_ops_common.configs.resource_collecting_config.List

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

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getCollectingDescriptorByIndex", 
    "getCollectingDescriptors", 
    "getCollectingNotifyTimeout", 
    "getFriendResources", 
    "getNextCollectingDescriptor", 
    "getNoFriendsNotifyTimeout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getCollectingDescriptorByIndex

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig"
}

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getCollectingDescriptors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig"
}

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getCollectingNotifyTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig"
}

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig"
}

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getNextCollectingDescriptor

- Kind: method
- Signature: (self, activeIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig"
}

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getNoFriendsNotifyTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig"
}

### holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COLLECTINGS", 
    "COLLECTING_ID", 
    "CONFIG_NAME", 
    "COOLDOWN", 
    "FRIEND_RESOURCES", 
    "NOTIFY_NO_FRIENDS_TIMEOUT", 
    "NOTIFY_TIMEOUT", 
    "RESOURCES", 
    "RESOURCES_COLLECTING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.configs.resource_collecting_config.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor — DECLARES_METHOD → holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getCollectingCooldown (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor — DECLARES_METHOD → holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getID (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor — DECLARES_METHOD → holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getResources (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor — DECLARES_METHOD → holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor.getSkippedDaysAmount (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.CollectingDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.resource_collecting_config.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- holiday_ops_common.configs.resource_collecting_config.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- holiday_ops_common.configs.resource_collecting_config.List — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops_common.configs.resource_collecting_config.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig — DECLARES_METHOD → holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getCollectingDescriptorByIndex (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig — DECLARES_METHOD → holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getCollectingDescriptors (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig — DECLARES_METHOD → holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getCollectingNotifyTimeout (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig — DECLARES_METHOD → holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getFriendResources (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig — DECLARES_METHOD → holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getNextCollectingDescriptor (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig — DECLARES_METHOD → holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig.getNoFriendsNotifyTimeout (Runtime class dictionary)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops_common.configs.resource_collecting_config.ResourceCollectingConsts — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:30Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 17 relationships.
