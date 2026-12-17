# gui.impl.auxiliary.tankman_operations runtime API

- Module: gui.impl.auxiliary.tankman_operations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:53Z
- Symbols: 282
- Resources: 0

## Runtime symbols

### gui.impl.auxiliary.tankman_operations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "Array", 
    "CardState", 
    "CardType", 
    "CrewConstants", 
    "CrewSkillModel", 
    "Currency", 
    "CurrencySize", 
    "CurrencyType", 
    "DialogTankmanModel", 
    "DynamicTooltipModel", 
    "FREE", 
    "IGoodiesCache", 
    "ITEM_PRICE_FREE", 
    "ItemPrice", 
    "MAX_SKILLS_EFFICIENCY", 
    "MAX_SKILL_LEVEL", 
    "MONEY_FREE", 
    "MONEY_ZERO_CREDITS", 
    "MONEY_ZERO_GOLD", 
    "Money", 
    "MoneyForPurchase", 
    "PriceCardModel", 
    "R", 
    "Settings", 
    "TYPE_CHECKING", 
    "TankmanDescr", 
    "TooltipType", 
    "_DEFAULT_TITLE_LOC", 
    "_IMAGE", 
    "_LEVEL_TO_HIGHLIGHT", 
    "_MINIMUM_TO_HIGHLIGHT", 
    "_RESET_LOC", 
    "_RETRAIN_LOC", 
    "_toPercents", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getNewSkillModel", 
    "getOperationCardState", 
    "getPriceData", 
    "getPriceDescriptionData", 
    "getPurchaseMoneyState", 
    "getSkillModel", 
    "getSkillResetPriceDescriptionData", 
    "getUserPrefsDropSkills", 
    "isTransactionValid", 
    "iteritems", 
    "json", 
    "packBaseTankman", 
    "packBonusSkills", 
    "packMajorSkills", 
    "packMassRetrain", 
    "packPrice", 
    "packPriceCard", 
    "packPriceList", 
    "packRecertificationForm", 
    "packRetrainTankman", 
    "packSingleRetrain", 
    "packSkillReset", 
    "packSkillResetCustomValues", 
    "packSkillResetPrice", 
    "packSkillResetPriceCard", 
    "packSkills", 
    "packTooltipModel", 
    "range", 
    "setUserPrefsDropSkills", 
    "skillModelSetup", 
    "typing"
  ]
}

### gui.impl.auxiliary.tankman_operations.Array

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

### gui.impl.auxiliary.tankman_operations.Array.addArray

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.addBool

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.addMap

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.addNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.addReal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.addResource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.addString

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.addViewModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.getValue

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.remove

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.removeValues

- Kind: method
- Signature: (self, indexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "indexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.reserve

- Kind: method
- Signature: (self, capacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capacity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Array.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Array", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.auxiliary.tankman_operations.CardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "DISABLED", 
    "SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.auxiliary.tankman_operations.CardType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "RESET", 
    "RETRAIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.auxiliary.tankman_operations.CrewConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DONT_SHOW_LEVEL", 
    "MAX_BONUS_SKILLS_AMOUNT", 
    "MAX_FULL_SKILLS_FOR_DISCOUNT", 
    "MAX_MAJOR_SKILLS_AMOUNT", 
    "NEW_SKILL", 
    "NO_TANKMAN", 
    "SKILL_EFFICIENCY_MAX_LEVEL", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SKILL_MAX_LEVEL", 
    "SKILL_MIN_LEVEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.auxiliary.tankman_operations.CrewConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.CrewConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/crew_constants.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.CrewSkillModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getCustomName", 
    "setCustomName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel"
  ]
}

### gui.impl.auxiliary.tankman_operations.CrewSkillModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.CrewSkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.CrewSkillModel.getCustomName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.CrewSkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.CrewSkillModel.setCustomName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.CrewSkillModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.auxiliary.tankman_operations.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Currency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.auxiliary.tankman_operations.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Currency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "currencyName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/money.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.CurrencySize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BIG", 
    "LARGE", 
    "SMALL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.auxiliary.tankman_operations.CurrencyType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
    "ELITEXP", 
    "EQUIPCOIN", 
    "FREEXP", 
    "GOLD", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.auxiliary.tankman_operations.DialogTankmanModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getFullSkillsCount", 
    "getPrevSkillEfficiency", 
    "getSkillEfficiency", 
    "setFullSkillsCount", 
    "setPrevSkillEfficiency", 
    "setSkillEfficiency"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.dialogs.dialog_tankman_base_model.DialogTankmanBaseModel"
  ]
}

### gui.impl.auxiliary.tankman_operations.DialogTankmanModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DialogTankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/dialog_tankman_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.DialogTankmanModel.getFullSkillsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DialogTankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/dialog_tankman_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.DialogTankmanModel.getPrevSkillEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DialogTankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/dialog_tankman_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.DialogTankmanModel.getSkillEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DialogTankmanModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/dialog_tankman_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.DialogTankmanModel.setFullSkillsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DialogTankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/dialog_tankman_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.DialogTankmanModel.setPrevSkillEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DialogTankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/dialog_tankman_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.DialogTankmanModel.setSkillEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DialogTankmanModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/dialog_tankman_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.DynamicTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getBody", 
    "getContentId", 
    "getHeader", 
    "getTargetId", 
    "setBody", 
    "setContentId", 
    "setHeader", 
    "setTargetId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.auxiliary.tankman_operations.DynamicTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DynamicTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/dynamic_tooltip_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.getBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DynamicTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/dynamic_tooltip_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.getContentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DynamicTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/dynamic_tooltip_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.getHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DynamicTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/dynamic_tooltip_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.getTargetId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DynamicTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/dynamic_tooltip_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.setBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DynamicTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/dynamic_tooltip_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.setContentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DynamicTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/dynamic_tooltip_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.setHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DynamicTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/dynamic_tooltip_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.setTargetId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.DynamicTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/dynamic_tooltip_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.FREE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.auxiliary.tankman_operations.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.impl.auxiliary.tankman_operations.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "demountKitID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "discoutID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goodieID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mentoringLicenseID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.IGoodiesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "recertificationFormID", 
      "currency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.IGoodiesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.IGoodiesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/goodies.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.ItemPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.auxiliary.tankman_operations.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.ItemPrice"
}

### gui.impl.auxiliary.tankman_operations.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.ItemPrice", 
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
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.ItemPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/gui_item_economics.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.ItemPrice"
}

### gui.impl.auxiliary.tankman_operations.MAX_SKILLS_EFFICIENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.auxiliary.tankman_operations.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.auxiliary.tankman_operations.Money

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

### gui.impl.auxiliary.tankman_operations.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money"
}

### gui.impl.auxiliary.tankman_operations.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money"
}

### gui.impl.auxiliary.tankman_operations.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money"
}

### gui.impl.auxiliary.tankman_operations.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money"
}

### gui.impl.auxiliary.tankman_operations.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money"
}

### gui.impl.auxiliary.tankman_operations.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money"
}

### gui.impl.auxiliary.tankman_operations.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money"
}

### gui.impl.auxiliary.tankman_operations.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.Money", 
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

### gui.impl.auxiliary.tankman_operations.MoneyForPurchase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ENOUGH", 
    "ENOUGH_WITH_EXCHANGE", 
    "NOT_ENOUGH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "cardTooltip", 
    "getCardState", 
    "getCardTooltipType", 
    "getCardType", 
    "getDescription", 
    "getIcon", 
    "getId", 
    "getKwargs", 
    "getPriceList", 
    "getPriceListType", 
    "getPriceTooltipType", 
    "getPriceType", 
    "getSelectedOptionIdx", 
    "getTitle", 
    "price", 
    "priceTooltip", 
    "setCardState", 
    "setCardType", 
    "setDescription", 
    "setIcon", 
    "setId", 
    "setKwargs", 
    "setPriceList", 
    "setSelectedOptionIdx", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.cardTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel"
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.getCardState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.getCardTooltipType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.getCardType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.getKwargs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.getPriceList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.getPriceListType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.getPriceTooltipType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.getPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.getSelectedOptionIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel"
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.priceTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel"
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.setCardState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.setCardType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.setKwargs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.setPriceList

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.setSelectedOptionIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.PriceCardModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.PriceCardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/dialogs/price_card_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 88, 
  "attribute_names": [
    "_TankmanDescr__findAffordableLevel", 
    "_TankmanDescr__initBonusSkillLevels", 
    "_TankmanDescr__initFromCompactDescr", 
    "_TankmanDescr__levelUpLastSkill", 
    "_TankmanDescr__paramsOnVehicle", 
    "_TankmanDescr__readSkills", 
    "_updateRank", 
    "addSkill", 
    "addXP", 
    "bonusSkills", 
    "bonusSkillsLevels", 
    "checkCrewRestrictionsByVehicleTags", 
    "checkRestrictionsByVehicleTags", 
    "checkSkillsRestrictionsByVehicleTags", 
    "dropIrrelevantSkills", 
    "dropSkill", 
    "dropSkills", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "freeSkills", 
    "freeXP", 
    "getActiveBonusSkills", 
    "getActiveSkills", 
    "getActiveSkillsMask", 
    "getBattleXpGainFactor", 
    "getBonusSkillsForRole", 
    "getFullSkillsCount", 
    "getNewBonusSkillsCount", 
    "getNewSkillsCount", 
    "getPassport", 
    "getPossibleBonusSkills", 
    "getResidualXpForNextSkillLevel", 
    "getRestrictions", 
    "getRoleBonusSkills", 
    "getSkillLevelFromXp", 
    "getSkillsCountFromXp", 
    "getSkillsMask", 
    "getTotalSkillsProgress", 
    "getTotalSkillsProgressPercent", 
    "getXpCostForSkillsLevels", 
    "gid", 
    "group", 
    "hasMaxEfficiency", 
    "hasSkills", 
    "irrelevantSkills", 
    "isFreeDropSkills", 
    "isFreeSkillCompletionRequiped", 
    "isMaxSkillXp", 
    "isMaxedXp", 
    "isOwnVehicleOrPremium", 
    "isRestorable", 
    "isUnique", 
    "kpi", 
    "lastSkillLevel", 
    "lastSkillNumber", 
    "lastSkillSeqNumber", 
    "levelUpXpCost", 
    "makeCompactDescr", 
    "maxSkillsCount", 
    "nativeRoles", 
    "needEfficiencyXP", 
    "needXpForMaxSkills", 
    "needXpForVeteran", 
    "newFreeSkillsCount", 
    "replaceFreeSkill", 
    "replacePassport", 
    "respecialize", 
    "roleID", 
    "roleLevel", 
    "selectedBonusSkillsCount", 
    "selectedFreeSkills", 
    "selectedFreeSkillsCount", 
    "selectedSkills", 
    "selectedSkillsCount", 
    "skillLevel", 
    "skillLevels", 
    "skillUpXpCost", 
    "skills", 
    "skillsEfficiency", 
    "totalBonusSkills", 
    "totalMajorSkills", 
    "totalXP", 
    "truncateXP", 
    "validatePassport", 
    "validateSkill", 
    "validateSkillEquipment", 
    "validateSkillUtilization", 
    "vehicleTypeCompDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr._TankmanDescr__findAffordableLevel

- Kind: method
- Signature: (self, currentLevel, skillNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentLevel", 
      "skillNum"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr._TankmanDescr__initBonusSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr._TankmanDescr__initFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, battleOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "battleOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr._TankmanDescr__levelUpLastSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr._TankmanDescr__paramsOnVehicle

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr._TankmanDescr__readSkills

- Kind: method
- Signature: (self, cd, numSkills)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cd", 
      "numSkills"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr._updateRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.addSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillName", 
      "utilizationType", 
      "useFree"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1", 
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.addXP

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "xp", 
      "truncateXP", 
      "isCheckForEfficiency"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.checkCrewRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.checkRestrictionsByVehicleTags

- Kind: method
- Signature: (self, restrictionType, errorMessage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restrictionType", 
      "errorMessage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.checkSkillsRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.dropIrrelevantSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.dropSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillName", 
      "xpReuseFraction", 
      "truncateXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.0", 
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.dropSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "xpReuseFraction", 
      "throwIfNoChange", 
      "truncateXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.0", 
      "True", 
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getActiveBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tmanIndx", 
      "vehDescrType"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getActiveSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getActiveSkillsMask

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tmanIndx", 
      "vehDescrType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getBattleXpGainFactor

- Kind: method
- Signature: (self, vehicleType, commanderTutorXpBonusFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleType", 
      "commanderTutorXpBonusFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getBonusSkillsForRole

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getFullSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "withFree", 
      "xp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getNewBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "role"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getNewSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fullOnly", 
      "withFree"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1054, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getPassport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getPossibleBonusSkills

- Kind: method
- Signature: (self, bonusRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getResidualXpForNextSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currSkillsCount", 
      "currSkillLevel", 
      "extraXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 960, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getRoleBonusSkills

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "activeRoles"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getSkillLevelFromXp

- Kind: method
- Signature: (skillsNum, availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skillsNum", 
      "availableXp"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getSkillsCountFromXp

- Kind: method
- Signature: (availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "availableXp"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getSkillsMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getTotalSkillsProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "withFree", 
      "extraXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getTotalSkillsProgressPercent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "withFree", 
      "extraXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.getXpCostForSkillsLevels

- Kind: method
- Signature: (lastSkillLevel, lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "lastSkillLevel", 
      "lastSkillSeqNum"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.gid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.group

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.hasMaxEfficiency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraXp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.hasSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.irrelevantSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.isFreeDropSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.isFreeSkillCompletionRequiped

- Kind: method
- Signature: (self, curUtilization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "curUtilization"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.isMaxSkillXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.isMaxedXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.isOwnVehicleOrPremium

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleDescrType", 
      "isCheckWotPlus"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.lastSkillLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.lastSkillNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.lastSkillSeqNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.levelUpXpCost

- Kind: method
- Signature: (fromSkillLevel, skillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fromSkillLevel", 
      "skillSeqNum"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.nativeRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.needEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.needXpForMaxSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.needXpForVeteran

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.replaceFreeSkill

- Kind: method
- Signature: (self, oldSkillName, newSkillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldSkillName", 
      "newSkillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.replacePassport

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.respecialize

- Kind: method
- Signature: (self, newVehicleTypeID, newSkillsEfficiency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newVehicleTypeID", 
      "newSkillsEfficiency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.roleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.selectedBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "role"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.selectedFreeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.selectedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.selectedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.skillLevel

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.skillLevels

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "activeRoles"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.skillUpXpCost

- Kind: method
- Signature: (lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "lastSkillSeqNum"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.totalBonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.totalMajorSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.totalXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.truncateXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.validatePassport

- Kind: method
- Signature: (self, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "isPremium", 
      "isFemale", 
      "fnGroupID", 
      "firstNameID", 
      "lnGroupID", 
      "lastNameID", 
      "iGroupID", 
      "iconID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.validateSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillName", 
      "utilizationType", 
      "battleOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.validateSkillEquipment

- Kind: method
- Signature: (self, vehDescr, idxInCrew, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "idxInCrew", 
      "equipment"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.validateSkillUtilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillName", 
      "utilizationType", 
      "battleOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.TankmanDescr.vehicleTypeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.TankmanDescr"
}

### gui.impl.auxiliary.tankman_operations.TooltipType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ABSENT", 
    "BACKPORT", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.auxiliary.tankman_operations._LEVEL_TO_HIGHLIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.auxiliary.tankman_operations._MINIMUM_TO_HIGHLIGHT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.auxiliary.tankman_operations._toPercents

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
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.getNewSkillModel

- Kind: function
- Signature: (level=100)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "100"
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.getOperationCardState

- Kind: function
- Signature: (itemPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemPrice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.getPriceData

- Kind: function
- Signature: (itemPrice, rIconPath, rTitlePath, isFreeReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "itemPrice", 
      "rIconPath", 
      "rTitlePath", 
      "isFreeReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.getPriceDescriptionData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "itemPrice", 
      "value", 
      "descLoc", 
      "isHighlight"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.auxiliary.tankman_operations.getPurchaseMoneyState

- Kind: function
- Signature: (price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/customization/shared.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.getSkillModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "tman", 
      "skill", 
      "role", 
      "customGetters"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.getSkillResetPriceDescriptionData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "itemPrice", 
      "xpReuseFractionPerc", 
      "descLoc", 
      "isHighlight"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.auxiliary.tankman_operations.getUserPrefsDropSkills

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
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.isTransactionValid

- Kind: function
- Signature: (moneyState, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "moneyState", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/customization/shared.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.auxiliary.tankman_operations.packBaseTankman

- Kind: function
- Signature: (vmTankman, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vmTankman", 
      "tankman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.packBonusSkills

- Kind: function
- Signature: (skillsData, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skillsData", 
      "tankman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.packMajorSkills

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "skillsData", 
      "tankman", 
      "customGetters"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.packMassRetrain

- Kind: function
- Signature: (wulfList, priceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "wulfList", 
      "priceData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.packPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "priceModel", 
      "priceDataItem", 
      "rIconPath", 
      "rTitlePath"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:_wulf.ResAccessor>", 
      "<default:_wulf.ResAccessor>"
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.packPriceCard

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "priceDataItem", 
      "packCustomValues", 
      "rIconPath", 
      "rTitlePath"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:_wulf.ResAccessor>", 
      "<default:_wulf.ResAccessor>"
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.packPriceList

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "wulfList", 
      "priceData", 
      "packCustomValues", 
      "rIconPath", 
      "rTitlePath"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:_wulf.ResAccessor>", 
      "<default:_wulf.ResAccessor>"
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.packRecertificationForm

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
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.auxiliary.tankman_operations.packRetrainTankman

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vmTankman", 
      "tankman", 
      "skillEfficiency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.packSingleRetrain

- Kind: function
- Signature: (wulfList, priceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "wulfList", 
      "priceData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.packSkillReset

- Kind: function
- Signature: (wulfList, priceData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "wulfList", 
      "priceData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.packSkillResetCustomValues

- Kind: function
- Signature: (cardVM, customData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cardVM", 
      "customData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.packSkillResetPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "priceModel", 
      "priceDataItem", 
      "rIconPath", 
      "rTitlePath"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:_wulf.ResAccessor>", 
      "<default:_wulf.ResAccessor>"
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.packSkillResetPriceCard

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "priceDataItem", 
      "rIconPath", 
      "rTitlePath"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:_wulf.ResAccessor>", 
      "<default:_wulf.ResAccessor>"
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.packSkills

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "skillsData", 
      "tankman", 
      "skillEfficiency"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.packTooltipModel

- Kind: function
- Signature: (model, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.impl.auxiliary.tankman_operations.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.tankman_operations.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.range"
}

### gui.impl.auxiliary.tankman_operations.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.range"
}

### gui.impl.auxiliary.tankman_operations.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.tankman_operations.range"
}

### gui.impl.auxiliary.tankman_operations.setUserPrefsDropSkills

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "val"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/tankman_operations.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.tankman_operations.skillModelSetup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "customGetters", 
      "checkIrrelevant"
    ], 
    "code_flags": 75, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_model_setup.py", 
    "first_line": 128, 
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

- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.addArray (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.addBool (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.addMap (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.addNumber (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.addReal (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.addResource (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.addString (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.addViewModel (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.clear (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.getValue (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.invalidate (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.remove (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.removeValues (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.reserve (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.setArray (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.setBool (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.setMap (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.setNumber (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.setReal (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.setResource (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.setString (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.setViewModel (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Array.transaction (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Array — INHERITS → typing.Iterable (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.CardState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.CardType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.CrewConstants — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.CrewConstants._initialize (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.CrewConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.CrewSkillModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.CrewSkillModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.CrewSkillModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.CrewSkillModel.getCustomName (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.CrewSkillModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.CrewSkillModel.setCustomName (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.CrewSkillModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.CurrencySize — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.CurrencyType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.Currency — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Currency.convertExternal (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Currency — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Currency — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.DialogTankmanModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DialogTankmanModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DialogTankmanModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DialogTankmanModel.getFullSkillsCount (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DialogTankmanModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DialogTankmanModel.getPrevSkillEfficiency (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DialogTankmanModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DialogTankmanModel.getSkillEfficiency (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DialogTankmanModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DialogTankmanModel.setFullSkillsCount (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DialogTankmanModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DialogTankmanModel.setPrevSkillEfficiency (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DialogTankmanModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DialogTankmanModel.setSkillEfficiency (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DialogTankmanModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.dialogs.dialog_tankman_base_model.DialogTankmanBaseModel (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.DynamicTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DynamicTooltipModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DynamicTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.getBody (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DynamicTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.getContentId (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DynamicTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.getHeader (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DynamicTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.getTargetId (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DynamicTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.setBody (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DynamicTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.setContentId (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DynamicTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.setHeader (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DynamicTooltipModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.DynamicTooltipModel.setTargetId (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.DynamicTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.IGoodiesCache — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.IGoodiesCache — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.IGoodiesCache — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.IGoodiesCache — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.IGoodiesCache — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.IGoodiesCache — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.IGoodiesCache — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.IGoodiesCache — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.IGoodiesCache — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.IGoodiesCache — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.IGoodiesCache — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.IGoodiesCache — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.IGoodiesCache — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.IGoodiesCache — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.ItemPrice — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.ItemPrice — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.ItemPrice — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.ItemPrice.getCurrency (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.ItemPrice — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.ItemPrice — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.ItemPrice.isDefined (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.ItemPrice — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.ItemPrice.defPrice (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.ItemPrice — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.ItemPrice.price (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.MoneyForPurchase — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money._Money__convert (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money._copy (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money._setValue (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.apply (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.copy (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.exchange (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.get (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.getCurrency (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.getNegative (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.getPositive (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.getShortage (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.getSignValue (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.hasMoney (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.isCompound (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.isDefined (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.isSet (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.items (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.iterallitems (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.iteritems (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.makeFrom (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.makeMoney (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.replace (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.replaceAll (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.toAbs (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.toDict (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.toDictsList (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.toNonNegative (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.Money.toSignDict (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.Money.bpcoin (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.Money.credits (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.Money.crystal (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.Money.currencies (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.Money.equipCoin (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.Money.eventCoin (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.Money — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.Money.gold (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.getCardState (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.getCardTooltipType (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.getCardType (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.getDescription (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.getIcon (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.getId (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.getKwargs (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.getPriceList (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.getPriceListType (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.getPriceTooltipType (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.getPriceType (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.getSelectedOptionIdx (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.getTitle (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.setCardState (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.setCardType (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.setDescription (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.setIcon (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.setId (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.setKwargs (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.setPriceList (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.setSelectedOptionIdx (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.PriceCardModel.setTitle (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.PriceCardModel.cardTooltip (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.PriceCardModel.price (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.PriceCardModel.priceTooltip (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.PriceCardModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr._TankmanDescr__findAffordableLevel (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr._TankmanDescr__initBonusSkillLevels (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr._TankmanDescr__initFromCompactDescr (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr._TankmanDescr__levelUpLastSkill (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr._TankmanDescr__paramsOnVehicle (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr._TankmanDescr__readSkills (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr._updateRank (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.addSkill (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.addXP (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.checkCrewRestrictionsByVehicleTags (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.checkRestrictionsByVehicleTags (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.checkSkillsRestrictionsByVehicleTags (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.dropIrrelevantSkills (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.dropSkill (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.dropSkills (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getActiveBonusSkills (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getActiveSkills (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getActiveSkillsMask (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getBattleXpGainFactor (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getBonusSkillsForRole (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getFullSkillsCount (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getNewBonusSkillsCount (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getNewSkillsCount (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getPassport (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getPossibleBonusSkills (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getResidualXpForNextSkillLevel (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getRestrictions (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getRoleBonusSkills (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getSkillLevelFromXp (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getSkillsCountFromXp (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getSkillsMask (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getTotalSkillsProgress (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getTotalSkillsProgressPercent (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.getXpCostForSkillsLevels (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.hasMaxEfficiency (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.hasSkills (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.isFreeDropSkills (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.isFreeSkillCompletionRequiped (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.isMaxSkillXp (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.isMaxedXp (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.isOwnVehicleOrPremium (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.isRestorable (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.levelUpXpCost (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.makeCompactDescr (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.replaceFreeSkill (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.replacePassport (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.respecialize (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.selectedBonusSkillsCount (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.skillLevel (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.skillLevels (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.skillUpXpCost (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.totalXP (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.truncateXP (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.validatePassport (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.validateSkill (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.validateSkillEquipment (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.TankmanDescr.validateSkillUtilization (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.bonusSkills (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.bonusSkillsLevels (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.earnedSkills (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.earnedSkillsCount (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.freeSkills (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.freeXP (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.gid (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.group (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.irrelevantSkills (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.isUnique (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.kpi (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.lastSkillLevel (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.lastSkillNumber (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.lastSkillSeqNumber (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.maxSkillsCount (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.nativeRoles (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.needEfficiencyXP (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.needXpForMaxSkills (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.needXpForVeteran (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.newFreeSkillsCount (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.roleID (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.roleLevel (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.selectedFreeSkills (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.selectedFreeSkillsCount (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.selectedSkills (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.selectedSkillsCount (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.skills (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.skillsEfficiency (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.totalBonusSkills (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.totalMajorSkills (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.TankmanDescr.vehicleTypeCompDescr (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.TankmanDescr — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.TooltipType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations.range — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.range._newrange__getitem_slice (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.range — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.range.count (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.range — DECLARES_METHOD → gui.impl.auxiliary.tankman_operations.range.index (Runtime class dictionary)
- gui.impl.auxiliary.tankman_operations.range — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.range.start (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.range — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.range.step (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.range — DECLARES_PROPERTY → gui.impl.auxiliary.tankman_operations.range.stop (Runtime property descriptor)
- gui.impl.auxiliary.tankman_operations.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.impl.auxiliary.tankman_operations — IMPORTS → Settings (Runtime module namespace reference)
- gui.impl.auxiliary.tankman_operations — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.auxiliary.tankman_operations — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.auxiliary.tankman_operations — IMPORTS → json (Runtime module namespace reference)
- gui.impl.auxiliary.tankman_operations — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:53Z | runtime_introspection | Read-only REPL inventory: 282 symbols and 251 relationships.
