# gui.lootbox_system.base.bonuses_helpers runtime API

- Module: gui.lootbox_system.base.bonuses_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:40Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### gui.lootbox_system.base.bonuses_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "AwardsManager", 
    "EQUIPMENT_TYPES", 
    "ITEM_TYPE_INDICES", 
    "Money", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "REWARDS_GROUP_NAME_RES", 
    "RewardRowModel", 
    "RewardsGroup", 
    "_BONUSES", 
    "_getLootBoxBonuses", 
    "_groupBonuses", 
    "_mergeCompensations", 
    "backport", 
    "deepcopy", 
    "getGoodiesFilter", 
    "getItemByCompactDescr", 
    "getItemsFilter", 
    "getNonQuestBonuses", 
    "getTankmenFilter", 
    "getVehiclesFilter", 
    "isBattleBooster", 
    "isCrewBook", 
    "isOptionalDevice", 
    "izip_longest", 
    "listitems", 
    "mergeBonuses", 
    "namedtuple", 
    "noCompensation", 
    "packBonusGroups", 
    "packBonusModelAndTooltipData", 
    "parseIntCompactDescr", 
    "splitBonuses"
  ]
}

### gui.lootbox_system.base.bonuses_helpers.AwardsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_AwardsManager__bonusesLayout", 
    "bonusesLayoutUpdate", 
    "composeBonuses", 
    "finalize", 
    "getIsVisible", 
    "getRarity", 
    "init", 
    "sortBonuses", 
    "sortMergeBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.bonusesLayoutUpdate

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/awards_manager.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.composeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "eventName", 
      "rewards", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/lootbox_system/base/awards_manager.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.finalize

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/awards_manager.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.getIsVisible

- Kind: method
- Signature: (cls, eventName, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "eventName", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/awards_manager.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.getRarity

- Kind: method
- Signature: (cls, eventName, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "eventName", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/awards_manager.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.init

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/awards_manager.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.sortBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "eventName", 
      "bonuses", 
      "reverse"
    ], 
    "code_flags": 3, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/lootbox_system/base/awards_manager.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.AwardsManager.sortMergeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.AwardsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "eventName", 
      "bonuses", 
      "reverse"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/lootbox_system/base/awards_manager.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.EQUIPMENT_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

### gui.lootbox_system.base.bonuses_helpers.ITEM_TYPE_INDICES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### gui.lootbox_system.base.bonuses_helpers.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.bonuses_helpers.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "function", 
      "other"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "values", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

### gui.lootbox_system.base.bonuses_helpers.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

### gui.lootbox_system.base.bonuses_helpers.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

### gui.lootbox_system.base.bonuses_helpers.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

### gui.lootbox_system.base.bonuses_helpers.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

### gui.lootbox_system.base.bonuses_helpers.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

### gui.lootbox_system.base.bonuses_helpers.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "currency", 
      "toCurrency", 
      "rate", 
      "default", 
      "useDiscounts"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "default"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 798, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money"
}

### gui.lootbox_system.base.bonuses_helpers.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "byWeight"
    ], 
    "code_flags": 24675, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "moneyTuple"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "values"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 830, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.Money", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.RECRUIT_TMAN_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getLabel", 
    "getRewardsCount", 
    "getRewardsType", 
    "rewards", 
    "setLabel", 
    "setRewardsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardRowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/reward_row_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardRowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/reward_row_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel.getRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardRowModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/reward_row_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardRowModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/reward_row_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel.rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardRowModel"
}

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardRowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/reward_row_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.RewardRowModel.setRewardsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardRowModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/reward_row_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

RewardsGroup(name, bonusTypes, bonuses, filterFuncs)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonusTypes", 
    "bonuses", 
    "filterFuncs", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardsGroup", 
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

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new RewardsGroup object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardsGroup", 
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

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new RewardsGroup object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardsGroup", 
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

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup.bonusTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardsGroup"
}

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardsGroup"
}

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup.filterFuncs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardsGroup"
}

### gui.lootbox_system.base.bonuses_helpers.RewardsGroup.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_helpers.RewardsGroup"
}

### gui.lootbox_system.base.bonuses_helpers._getLootBoxBonuses

- Kind: function
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewards"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_helpers.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers._groupBonuses

- Kind: function
- Signature: (bonuses, groupsLayout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonuses", 
      "groupsLayout"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_helpers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers._mergeCompensations

- Kind: function
- Signature: (bonusesGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusesGroup"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_helpers.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "memo", 
      "_nil"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.getGoodiesFilter

- Kind: function
- Signature: (conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "conditions"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_helpers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.getItemByCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.getItemsFilter

- Kind: function
- Signature: (conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "conditions"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_helpers.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "bonusesDict", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.getTankmenFilter

- Kind: function
- Signature: (tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tokens"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_helpers.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.getVehiclesFilter

- Kind: function
- Signature: (conditions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "conditions"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_helpers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.isBattleBooster

- Kind: function
- Signature: (itemTypeID, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemTypeID", 
      "itemCD"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_helpers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.isCrewBook

- Kind: function
- Signature: (itemTypeID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemTypeID", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_helpers.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.isOptionalDevice

- Kind: function
- Signature: (itemTypeID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemTypeID", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_helpers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.izip_longest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip_longest(iter1 [,iter2 [...]], [fillvalue=None]) --> izip_longest object

Return an izip_longest object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the longest iterable in the argument sequence
is exhausted and then it raises StopIteration.  When the shorter iterables
are exhausted, the fillvalue is substituted in their place.  The fillvalue
defaults to None or can be specified by a keyword argument.


Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.bonuses_helpers.listitems

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.mergeBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 4012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.namedtuple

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

### gui.lootbox_system.base.bonuses_helpers.noCompensation

- Kind: function
- Signature: (info, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "info", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_helpers.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.packBonusGroups

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "bonuses", 
      "groupModels", 
      "groupsLayout", 
      "eventName", 
      "tooltipsData", 
      "packer"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_helpers.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "bonuses", 
      "bonusModelsList", 
      "eventName", 
      "tooltipData", 
      "merge", 
      "packer", 
      "showLootboxCompensation"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_packers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_helpers.splitBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 4184, 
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

- gui.lootbox_system.base.bonuses_helpers.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.AwardsManager.bonusesLayoutUpdate (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.AwardsManager.composeBonuses (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.AwardsManager.finalize (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.AwardsManager.getIsVisible (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.AwardsManager.getRarity (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.AwardsManager.init (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.AwardsManager.sortBonuses (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.AwardsManager.sortMergeBonuses (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.AwardsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money._Money__convert (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money._copy (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money._setValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.apply (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.copy (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.exchange (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.extractMoneyDict (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.get (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.getCurrency (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.getNegative (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.getPositive (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.getSetCurrencies (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.getShortage (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.getSignValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.hasMoney (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.isCompound (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.isCurrencyDefined (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.isDefined (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.isSet (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.items (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.iterallitems (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.iteritems (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.makeFrom (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.makeMoney (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.replace (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.replaceAll (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.toAbs (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.toDict (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.toDictsList (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.toMoneyTuple (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.toNonNegative (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.Money.toSignDict (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_PROPERTY → gui.lootbox_system.base.bonuses_helpers.Money.bpcoin (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_PROPERTY → gui.lootbox_system.base.bonuses_helpers.Money.credits (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_PROPERTY → gui.lootbox_system.base.bonuses_helpers.Money.crystal (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_PROPERTY → gui.lootbox_system.base.bonuses_helpers.Money.currencies (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_PROPERTY → gui.lootbox_system.base.bonuses_helpers.Money.equipCoin (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_PROPERTY → gui.lootbox_system.base.bonuses_helpers.Money.eventCoin (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.Money — DECLARES_PROPERTY → gui.lootbox_system.base.bonuses_helpers.Money.gold (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_helpers.RewardRowModel — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.RewardRowModel._initialize (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardRowModel — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.RewardRowModel.getLabel (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardRowModel — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.RewardRowModel.getRewardsCount (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardRowModel — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.RewardRowModel.getRewardsType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardRowModel — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.RewardRowModel.setLabel (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardRowModel — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.RewardRowModel.setRewardsCount (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardRowModel — DECLARES_PROPERTY → gui.lootbox_system.base.bonuses_helpers.RewardRowModel.rewards (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.RewardRowModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.RewardsGroup._asdict (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.RewardsGroup._make (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup — DECLARES_METHOD → gui.lootbox_system.base.bonuses_helpers.RewardsGroup._replace (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup — DECLARES_PROPERTY → gui.lootbox_system.base.bonuses_helpers.RewardsGroup.bonusTypes (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup — DECLARES_PROPERTY → gui.lootbox_system.base.bonuses_helpers.RewardsGroup.bonuses (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup — DECLARES_PROPERTY → gui.lootbox_system.base.bonuses_helpers.RewardsGroup.filterFuncs (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup — DECLARES_PROPERTY → gui.lootbox_system.base.bonuses_helpers.RewardsGroup.name (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_helpers.RewardsGroup — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_helpers.izip_longest — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_helpers — EXPOSES_RUNTIME_INSTANCE → items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.lootbox_system.base.bonuses_helpers — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- gui.lootbox_system.base.bonuses_helpers — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:40Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 71 relationships.
