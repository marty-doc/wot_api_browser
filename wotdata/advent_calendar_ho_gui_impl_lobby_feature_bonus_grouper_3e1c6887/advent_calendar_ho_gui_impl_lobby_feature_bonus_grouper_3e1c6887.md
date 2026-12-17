# advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper runtime API

- Module: advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:10Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BaseRewardBonusGrouper", 
    "CurrentHOConstants", 
    "Enum", 
    "HOCurrency", 
    "IItemsCache", 
    "RewardBonusGrouper", 
    "RewardsBonusGroups", 
    "absolute_import", 
    "dependency"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_emptyExtractor", 
    "_extractCrewBook", 
    "_extractCurrencies", 
    "_extractCurrency", 
    "_extractCustomizations", 
    "_extractGoodies", 
    "_extractItems", 
    "_extractLootBoxes", 
    "_extractProgressionCustomizations", 
    "_extractTman", 
    "_extractTokens", 
    "_goodiesCache", 
    "group"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._emptyExtractor

- Kind: method
- Signature: (_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractCrewBook

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractCurrencies

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractCurrency

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractCustomizations

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractGoodies

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractItems

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractLootBoxes

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractProgressionCustomizations

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractTman

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractTokens

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper.group

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.CurrentHOConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.Enum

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

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.Enum", 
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

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.HOCurrency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "AMBER", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache"
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_extractBattleTokens", 
    "_extractCurrencies", 
    "_extractToy", 
    "_itemsCache"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractBattleTokens

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCurrencies

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractToy

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/bonus_grouper.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardsBonusGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BATTLE_BONUS_5X", 
    "COMPONENTS", 
    "CREDITS", 
    "CREW_BONUSES", 
    "CREW_MEMBER", 
    "DECAL", 
    "EXPERIMENTAL_EQUIPMENT", 
    "FREEXP", 
    "HO_COIN", 
    "LOOTBOX", 
    "MENTORING_LICENSE", 
    "NONE", 
    "NY_CURRENCY", 
    "NY_GP_TOKEN", 
    "NY_TOY", 
    "PREMIUM", 
    "RECERTIFICATION_FORM", 
    "RESERVE_COMBINED_EXP", 
    "RESERVE_CREDITS", 
    "RESERVE_EXP", 
    "STYLE_2D", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._emptyExtractor (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractCrewBook (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractCurrencies (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractCurrency (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractCustomizations (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractGoodies (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractItems (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractLootBoxes (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractProgressionCustomizations (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractTman (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper._extractTokens (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper.group (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.BaseRewardBonusGrouper — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.CurrentHOConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.Enum — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.Enum._convert (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.HOCurrency — INHERITS → __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache.fini (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache.init (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache.onDisconnected (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache.update (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache.items (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache — DECLARES_PROPERTY → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache.waitForSync (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractBattleTokens (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractCurrencies (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — DECLARES_METHOD → advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper._extractToy (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper — INHERITS → advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper.RewardsBonusGroups — INHERITS → enum.Enum (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.bonus_grouper — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:10Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 31 relationships.
