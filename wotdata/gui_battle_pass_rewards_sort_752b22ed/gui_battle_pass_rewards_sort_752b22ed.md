# gui.battle_pass.rewards_sort runtime API

- Module: gui.battle_pass.rewards_sort
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:59Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.battle_pass.rewards_sort

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "Enum", 
    "GUI_NATIONS", 
    "GUI_NATIONS_ORDER_INDEX", 
    "NONE_INDEX", 
    "_BASE_PATTERN", 
    "_Enum", 
    "_REWARDS_ORDER", 
    "_REWARDS_SORT_KEYS", 
    "_REWARDS_TYPES_ORDER", 
    "_REWARD_BATTLE_BOOSTER_EXTRACTOR", 
    "_REWARD_NAME_EXTRACTOR", 
    "_REWARD_NATION_EXTRACTOR", 
    "_Reward", 
    "_RewardType", 
    "_defaultItemSort", 
    "_extractRewardName", 
    "_extractRewardNation", 
    "_logger", 
    "_rewardSortByNation", 
    "_rewardSortByType", 
    "_rewardTypeSortKey", 
    "absolute_import", 
    "getItemsSortKey", 
    "getTypesSortKey", 
    "logging", 
    "partial", 
    "re", 
    "safeIndexOf", 
    "unique"
  ]
}

### gui.battle_pass.rewards_sort.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.rewards_sort.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.rewards_sort.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.rewards_sort.NONE_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_pass.rewards_sort._BASE_PATTERN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.rewards_sort._Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "makeValue"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.battle_pass.rewards_sort._Enum.makeValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.rewards_sort._Enum", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/rewards_sort.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.rewards_sort._Reward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ADDITIONAL_INVISIBILITY_DEVICE", 
    "ADDIT_INVISIBILITY_DEVICE", 
    "AIM_DRIVES", 
    "AIM_DRIVES_AIM_STABILIZER", 
    "AIM_STABILIZER", 
    "ANTI_FRAGMENTATION", 
    "BLUEPRINT", 
    "BROCHURE", 
    "CAMOUFLAGE", 
    "COMM_VIEW", 
    "CONFIGURATION", 
    "GROUSERS", 
    "GUIDE", 
    "HEALTH_RESERVE", 
    "HEALTH_RESERVE_ANTI_FRAGMENTATION", 
    "OPTICS", 
    "RADIO", 
    "RAMMER", 
    "ROT_MECHANISM", 
    "SIGHTS", 
    "SIGHTS_ENHANCED_AIM_DRIVES", 
    "STEREOSCOPE", 
    "TANK_RAMMER", 
    "TURBOCHARGER", 
    "TURBOCHARGER_ROT_MECHANISM", 
    "VENTILATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "gui.battle_pass.rewards_sort._Enum"
  ]
}

### gui.battle_pass.rewards_sort._RewardType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "BLUEPRINT", 
    "BROCHURE", 
    "CREW_BOOK", 
    "DEVICE", 
    "GUIDE", 
    "MODERNIZED_DEVICE", 
    "TROPHY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "gui.battle_pass.rewards_sort._Enum"
  ]
}

### gui.battle_pass.rewards_sort._defaultItemSort

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/rewards_sort.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.rewards_sort._extractRewardName

- Kind: function
- Signature: (rewardRawName, extractor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewardRawName", 
      "extractor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/rewards_sort.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.rewards_sort._extractRewardNation

- Kind: function
- Signature: (rewardRawName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewardRawName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/rewards_sort.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.rewards_sort._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.battle_pass.rewards_sort._rewardSortByNation

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/rewards_sort.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.rewards_sort._rewardSortByType

- Kind: function
- Signature: (rewardType, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rewardType", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/rewards_sort.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.rewards_sort._rewardTypeSortKey

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/rewards_sort.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.rewards_sort.getItemsSortKey

- Kind: function
- Signature: (rewardTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewardTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/rewards_sort.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.rewards_sort.getTypesSortKey

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/rewards_sort.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.rewards_sort.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.rewards_sort.safeIndexOf

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "item", 
      "collection", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.rewards_sort.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enumeration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 825, 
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

- gui.battle_pass.rewards_sort.Enum — DECLARES_METHOD → gui.battle_pass.rewards_sort.Enum._convert (Runtime class dictionary)
- gui.battle_pass.rewards_sort.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.rewards_sort._Enum — DECLARES_METHOD → gui.battle_pass.rewards_sort._Enum.makeValue (Runtime class dictionary)
- gui.battle_pass.rewards_sort._Enum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.battle_pass.rewards_sort._RewardType — INHERITS → gui.battle_pass.rewards_sort._Enum (Runtime class __bases__)
- gui.battle_pass.rewards_sort._Reward — INHERITS → gui.battle_pass.rewards_sort._Enum (Runtime class __bases__)
- gui.battle_pass.rewards_sort.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.rewards_sort — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_pass.rewards_sort — IMPORTS → logging (Runtime module namespace reference)
- gui.battle_pass.rewards_sort — IMPORTS → re (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:59Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 10 relationships.
