# holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers runtime API

- Module: holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:09Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BaseBonusUIPacker", 
    "BonusUIPacker", 
    "CurrentHOConstants", 
    "CurrentToyInfo", 
    "HOCurrency", 
    "HOLootBoxCurrenciesBonusUIPacker", 
    "HOLootBoxSimpleBonusUIPacker", 
    "HOToyBonusUIPacker", 
    "HO_RANDOM_RESOURCE", 
    "HO_TOYS", 
    "HO_TREE_COLORS", 
    "LootBoxCurrenciesBonusUIPacker", 
    "LootBoxSimpleBonusUIPacker", 
    "R", 
    "RandomHOToysPacker", 
    "SimpleBonusUIPacker", 
    "TooltipData", 
    "absolute_import", 
    "backport", 
    "createTooltipData", 
    "defaultdict", 
    "getDefaultBonusPackersMap", 
    "getHolidayOpsLootBoxesBonusPacker", 
    "getLootBoxesBonusPackerMap", 
    "getPreparedBonusModel", 
    "makeTooltip"
  ]
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BaseBonusUIPacker__collections", 
    "_getContentId", 
    "_getToolTip", 
    "_isCollectionItem", 
    "_pack", 
    "_packCommon", 
    "asyncGetToolTip", 
    "asyncPack", 
    "getContentId", 
    "getToolTip", 
    "isAsync", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._isCollectionItem

- Kind: method
- Signature: (cls, collectionItemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "collectionItemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.asyncGetToolTip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.asyncPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentHOConstants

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

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COLLECTION_NAME", 
    "_CurrentToyInfo__sortPriority", 
    "getSortPriority", 
    "getToyObject"
  ], 
  "bases": [
    "holiday_ops.toy_info._BackportToyInfo"
  ]
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo.getSortPriority

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo.getToyObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/toy_info.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOCurrency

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

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_packers.LootBoxCurrenciesBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/bonus_packers.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/bonus_packers.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getContentId", 
    "_getToolTip"
  ], 
  "bases": [
    "gui.lootbox_system.base.bonuses_packers.LootBoxSimpleBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/bonus_packers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/bonus_packers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOToyBonusUIPacker__eventName", 
    "_HOToyBonusUIPacker__mergeToys", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus", 
    "init"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._HOToyBonusUIPacker__mergeToys

- Kind: method
- Signature: (cls, toys)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "toys"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/bonus_packers.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/bonus_packers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/bonus_packers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/bonus_packers.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, toyId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "toyId", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/bonus_packers.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker.init

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/bonus_packers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HO_RANDOM_RESOURCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HO_TOYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HO_TREE_COLORS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LootBoxCurrenciesBonusUIPacker__eventName", 
    "_getContentId", 
    "_packSingleBonus", 
    "init"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_packers.py", 
    "first_line": 1031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_packers.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker.init

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_packers.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LootBoxSimpleBonusUIPacker__eventName", 
    "_getToolTip", 
    "_packSingleBonus", 
    "init"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_packers.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_packers.py", 
    "first_line": 338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker.init

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_packers.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_RandomHOToysPacker__eventName", 
    "_getToolTip", 
    "_packSingleBonus", 
    "init"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/bonus_packers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/bonus_packers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker.init

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/bonus_packers.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData", 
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

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData", 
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

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData", 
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

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData"
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData"
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData"
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData"
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData"
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tooltip", 
      "isSpecial", 
      "specialAlias", 
      "specialArgs", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.defaultdict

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

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.getDefaultBonusPackersMap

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
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.getHolidayOpsLootBoxesBonusPacker

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/lootbox_system/bonus_packers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.getLootBoxesBonusPackerMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_packers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.getPreparedBonusModel

- Kind: function
- Signature: (bonus, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_packers.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "header", 
      "body", 
      "note", 
      "attention"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 135, 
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

- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BaseBonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.getPackers (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker.pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentHOConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo.getSortPriority (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo.getToyObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.CurrentToyInfo — INHERITS → holiday_ops.toy_info._BackportToyInfo (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOCurrency — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxCurrenciesBonusUIPacker — INHERITS → gui.lootbox_system.base.bonuses_packers.LootBoxCurrenciesBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOLootBoxSimpleBonusUIPacker — INHERITS → gui.lootbox_system.base.bonuses_packers.LootBoxSimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._HOToyBonusUIPacker__mergeToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.HOToyBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker._getContentId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxCurrenciesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CurrenciesBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.LootBoxSimpleBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker._getToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.RandomHOToysPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker._pack (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.SimpleBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData._asdict (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData._make (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData — DECLARES_METHOD → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData._replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.isSpecial (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.specialAlias (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.specialArgs (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData.tooltip (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.lootbox_system.bonus_packers — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:09Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 63 relationships.
