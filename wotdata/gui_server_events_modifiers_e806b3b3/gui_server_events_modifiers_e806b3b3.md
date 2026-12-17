# gui.server_events.modifiers runtime API

- Module: gui.server_events.modifiers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:18Z
- Symbols: 277
- Resources: 0

## Runtime symbols

### gui.server_events.modifiers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 103, 
  "attribute_names": [
    "ABCMeta", 
    "ACTION_MODIFIER_TYPE", 
    "ACTION_SECTION_TYPE", 
    "ActionModifier", 
    "BoosterPriceMul", 
    "BoosterPriceSet", 
    "BoostersPriceAll", 
    "C11nPriceGroupPriceAll", 
    "C11nPriceGroupPriceByTagMul", 
    "C11nPriceGroupPriceMul", 
    "C11nPriceGroupPriceSet", 
    "CONST_CONTAINER", 
    "Currency", 
    "EconomicsMul", 
    "EconomicsSet", 
    "EquipmentPriceAll", 
    "EquipmentPriceMul", 
    "EquipmentPriceSet", 
    "EventStateModifier", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ITEM_TYPE_NAMES", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "LobbyHeaderTabCounterModifier", 
    "MONEY_UNDEFINED", 
    "MarathonEventModifier", 
    "OptDevicePriceAll", 
    "OptDevicePriceMul", 
    "OptDevicePriceSet", 
    "REQ_CRITERIA", 
    "ReferralModifier", 
    "ShellPriceAll", 
    "ShellPriceMul", 
    "ShellPriceNation", 
    "ShellPriceSet", 
    "TradeInModifier", 
    "VehPriceAll", 
    "VehPriceCond", 
    "VehPriceMul", 
    "VehPriceNation", 
    "VehPriceSet", 
    "VehRentPriceAll", 
    "VehRentPriceCond", 
    "VehRentPriceMul", 
    "VehRentPriceNation", 
    "VehRentPriceSet", 
    "VehSellPriceSet", 
    "_ActionDiscountValue", 
    "_BoosterPrice", 
    "_BuyPriceMul", 
    "_BuyPriceSet", 
    "_C11nPrice", 
    "_COMMON_CRITERIA", 
    "_DT", 
    "_DiscountsListAction", 
    "_ECONOMICS_SET_EXCLUDE_IN_GUI", 
    "_ECONOMICS_SET_EXCLUDE_IN_PARCING", 
    "_EquipmentPrice", 
    "_ItemsPrice", 
    "_ItemsPriceAll", 
    "_MODIFIERS", 
    "_MODIFIERS_DICT", 
    "_MODIFIERS_ORDER", 
    "_MULTIPLIER", 
    "_OptDevicePrice", 
    "_ParamContext", 
    "_PriceOpAbstract", 
    "_RentPriceMul", 
    "_RentPriceSet", 
    "_SellPriceMul", 
    "_ShellPrice", 
    "_SplitByCurrency", 
    "_VEH_TYPE_IDX", 
    "_VEH_TYPE_NAME", 
    "_VehiclePrice", 
    "_VehicleRentPrice", 
    "_freeze", 
    "_g_cache", 
    "_getDiscountByMultiplier", 
    "_getDiscountByValue", 
    "_getPercentDiscountByMultiplier", 
    "_getPercentDiscountByValue", 
    "_prepareVehData", 
    "abstractmethod", 
    "bwr", 
    "clearModifiersCache", 
    "compareModifiers", 
    "constants", 
    "defaultdict", 
    "dependency", 
    "formatters", 
    "getActionPrc", 
    "getModifierObj", 
    "makeRentID", 
    "namedtuple", 
    "nations", 
    "operator", 
    "typing", 
    "vehicles"
  ]
}

### gui.server_events.modifiers.ABCMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

### gui.server_events.modifiers.ABCMeta._dump_registry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ABCMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "file"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/abc.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ABCMeta.register

- Kind: method
- Signature: (cls, subclass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ABCMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "subclass"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/abc.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ACTION_MODIFIER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AVAILABILITY", 
    "DISCOUNT", 
    "RENT", 
    "SELLING"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.server_events.modifiers.ACTION_SECTION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "ALL_BOOSTERS", 
    "BOOSTER", 
    "CUSTOMIZATION", 
    "ECONOMICS", 
    "ITEM"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.server_events.modifiers.ActionModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_calcDiscountValue", 
    "_calculateDiscount", 
    "_parse", 
    "getDefaultDiscountType", 
    "getDefaultParamValue", 
    "getItemType", 
    "getName", 
    "getParamName", 
    "getParamValue", 
    "getParams", 
    "getSection", 
    "getType", 
    "getValues", 
    "packDiscounts", 
    "parse", 
    "splitModifiers", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.modifiers.ActionModifier._calcDiscountValue

- Kind: method
- Signature: (self, value, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier._calculateDiscount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cls", 
      "paramName", 
      "discountVal", 
      "defaultVal", 
      "discountType", 
      "discountValueCalculator"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier._parse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier.getDefaultDiscountType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier.getDefaultParamValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier.getItemType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier.getParamName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier.getParamValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier.getParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier.getSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier.getValues

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier.packDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sorting"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier.parse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier.splitModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ActionModifier.update

- Kind: method
- Signature: (self, modifier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ActionModifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifier"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.BoosterPriceMul

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMultName"
  ], 
  "bases": [
    "gui.server_events.modifiers._BoosterPrice", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

### gui.server_events.modifiers.BoosterPriceMul._getMultName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.BoosterPriceMul", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.BoosterPriceSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._BoosterPrice", 
    "gui.server_events.modifiers._BuyPriceSet"
  ]
}

### gui.server_events.modifiers.BoostersPriceAll

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getConditionResult", 
    "_getRequestCriteria", 
    "goodiesCache", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

### gui.server_events.modifiers.BoostersPriceAll._getConditionResult

- Kind: method
- Signature: (self, nation, goldPriceMult, creditsPriceMult, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.BoostersPriceAll", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "nation", 
      "goldPriceMult", 
      "creditsPriceMult", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.BoostersPriceAll._getRequestCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.BoostersPriceAll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.BoostersPriceAll.packDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.BoostersPriceAll", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sorting"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.C11nPriceGroupPriceAll

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

### gui.server_events.modifiers.C11nPriceGroupPriceAll.packDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.C11nPriceGroupPriceAll", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sorting"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.C11nPriceGroupPriceByTagMul

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamName", 
    "_getParamPattern", 
    "_parse"
  ], 
  "bases": [
    "gui.server_events.modifiers.C11nPriceGroupPriceMul"
  ]
}

### gui.server_events.modifiers.C11nPriceGroupPriceByTagMul._getParamName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.C11nPriceGroupPriceByTagMul", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.C11nPriceGroupPriceByTagMul._getParamPattern

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.C11nPriceGroupPriceByTagMul", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.C11nPriceGroupPriceByTagMul._parse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.C11nPriceGroupPriceByTagMul", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.C11nPriceGroupPriceMul

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMultName"
  ], 
  "bases": [
    "gui.server_events.modifiers._C11nPrice", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

### gui.server_events.modifiers.C11nPriceGroupPriceMul._getMultName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.C11nPriceGroupPriceMul", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.C11nPriceGroupPriceSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._C11nPrice", 
    "gui.server_events.modifiers._BuyPriceSet"
  ]
}

### gui.server_events.modifiers.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.modifiers.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.Currency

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

### gui.server_events.modifiers.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.Currency", 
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

### gui.server_events.modifiers.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.Currency", 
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

### gui.server_events.modifiers.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.Currency", 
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

### gui.server_events.modifiers.EconomicsMul

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_calcCustomizationDiscountValue", 
    "_calcDiscountValue", 
    "_makeParamCtx"
  ], 
  "bases": [
    "gui.server_events.modifiers.EconomicsSet"
  ]
}

### gui.server_events.modifiers.EconomicsMul._calcCustomizationDiscountValue

- Kind: method
- Signature: (self, value, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsMul", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsMul._calcDiscountValue

- Kind: method
- Signature: (self, value, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsMul", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsMul._makeParamCtx

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsMul", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_calcCustomizationDiscountValue", 
    "_calculateDiscount", 
    "_calculateModifier", 
    "_extractCurrency", 
    "_makeParamCtx", 
    "_parse", 
    "getParamName", 
    "getParamValue", 
    "getValues", 
    "handlerBerthsPrices", 
    "handlerChangeRoleCost", 
    "handlerClanCreationCost", 
    "handlerCreditsDropSkillsCost", 
    "handlerCreditsTankmanCost", 
    "handlerExchangeRate", 
    "handlerExchangeRateForShellsAndEqs", 
    "handlerFreeXPConversionDiscrecity", 
    "handlerFreeXPToTManXPRate", 
    "handlerGoldDropSkillsCost", 
    "handlerGoldTankmanCost", 
    "handlerPaidDeluxeRemovalCost", 
    "handlerPaidRemovalCost", 
    "handlerPremiumPacket1", 
    "handlerPremiumPacket14", 
    "handlerPremiumPacket180", 
    "handlerPremiumPacket3", 
    "handlerPremiumPacket30", 
    "handlerPremiumPacket360", 
    "handlerPremiumPacket7", 
    "handlerPremiumPacket90", 
    "handlerSlotsPrices", 
    "handlerTradeInSellPriceFactor", 
    "handlerWinXPFactorMode", 
    "itemsCache", 
    "packDiscounts", 
    "splitModifiers"
  ], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

### gui.server_events.modifiers.EconomicsSet._calcCustomizationDiscountValue

- Kind: method
- Signature: (cls, value, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "value", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet._calculateDiscount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "paramName", 
      "discountVal", 
      "defaultVal", 
      "discountType", 
      "discountValueCalculator"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet._calculateModifier

- Kind: method
- Signature: (self, value, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "defaultValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 987, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet._extractCurrency

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet._makeParamCtx

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 807, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet._parse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.getParamName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.getParamValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 756, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.getValues

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerBerthsPrices

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerChangeRoleCost

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerClanCreationCost

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerCreditsDropSkillsCost

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerCreditsTankmanCost

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerExchangeRate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 877, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerExchangeRateForShellsAndEqs

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerFreeXPConversionDiscrecity

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerFreeXPToTManXPRate

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerGoldDropSkillsCost

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerGoldTankmanCost

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerPaidDeluxeRemovalCost

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerPaidRemovalCost

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket1

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket14

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket180

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket3

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket30

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 940, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket360

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 955, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket7

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket90

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerSlotsPrices

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerTradeInSellPriceFactor

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 960, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.handlerWinXPFactorMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.packDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sorting"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EconomicsSet.splitModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EconomicsSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EquipmentPriceAll

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getRequestCriteria"
  ], 
  "bases": [
    "gui.server_events.modifiers._SplitByCurrency", 
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

### gui.server_events.modifiers.EquipmentPriceAll._getRequestCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EquipmentPriceAll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EquipmentPriceMul

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMultName"
  ], 
  "bases": [
    "gui.server_events.modifiers._EquipmentPrice", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

### gui.server_events.modifiers.EquipmentPriceMul._getMultName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EquipmentPriceMul", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1032, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.EquipmentPriceSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._EquipmentPrice", 
    "gui.server_events.modifiers._BuyPriceSet"
  ]
}

### gui.server_events.modifiers.EventStateModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getState"
  ], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

### gui.server_events.modifiers.EventStateModifier.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.EventStateModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.server_events.modifiers.IGoodiesCache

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

### gui.server_events.modifiers.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache", 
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

### gui.server_events.modifiers.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache", 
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

### gui.server_events.modifiers.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache", 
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

### gui.server_events.modifiers.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache", 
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

### gui.server_events.modifiers.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache", 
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

### gui.server_events.modifiers.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache", 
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

### gui.server_events.modifiers.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache", 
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

### gui.server_events.modifiers.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache", 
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

### gui.server_events.modifiers.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache", 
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

### gui.server_events.modifiers.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache", 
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

### gui.server_events.modifiers.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache", 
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

### gui.server_events.modifiers.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache", 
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

### gui.server_events.modifiers.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache", 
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

### gui.server_events.modifiers.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IGoodiesCache", 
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

### gui.server_events.modifiers.IItemsCache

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

### gui.server_events.modifiers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.modifiers.IItemsCache"
}

### gui.server_events.modifiers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IItemsCache", 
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

### gui.server_events.modifiers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IItemsCache", 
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

### gui.server_events.modifiers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.modifiers.IItemsCache"
}

### gui.server_events.modifiers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IItemsCache", 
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

### gui.server_events.modifiers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.IItemsCache", 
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

### gui.server_events.modifiers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.modifiers.IItemsCache"
}

### gui.server_events.modifiers.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.modifiers.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.server_events.modifiers.LobbyHeaderTabCounterModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getAlias", 
    "getCounterValue"
  ], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

### gui.server_events.modifiers.LobbyHeaderTabCounterModifier.getAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.LobbyHeaderTabCounterModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.LobbyHeaderTabCounterModifier.getCounterValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.LobbyHeaderTabCounterModifier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.MarathonEventModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

### gui.server_events.modifiers.OptDevicePriceAll

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getRequestCriteria"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPriceAll", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

### gui.server_events.modifiers.OptDevicePriceAll._getRequestCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.OptDevicePriceAll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.OptDevicePriceMul

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMultName"
  ], 
  "bases": [
    "gui.server_events.modifiers._OptDevicePrice", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

### gui.server_events.modifiers.OptDevicePriceMul._getMultName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.OptDevicePriceMul", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1057, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.OptDevicePriceSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._OptDevicePrice", 
    "gui.server_events.modifiers._BuyPriceSet"
  ]
}

### gui.server_events.modifiers.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.modifiers.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.server_events.modifiers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.server_events.modifiers.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ReferralModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

### gui.server_events.modifiers.ShellPriceAll

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getRequestCriteria"
  ], 
  "bases": [
    "gui.server_events.modifiers._SplitByCurrency", 
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

### gui.server_events.modifiers.ShellPriceAll._getRequestCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ShellPriceAll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ShellPriceMul

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMultName"
  ], 
  "bases": [
    "gui.server_events.modifiers._ShellPrice", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

### gui.server_events.modifiers.ShellPriceMul._getMultName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ShellPriceMul", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ShellPriceNation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "splitModifiers"
  ], 
  "bases": [
    "gui.server_events.modifiers.ShellPriceAll"
  ]
}

### gui.server_events.modifiers.ShellPriceNation.splitModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.ShellPriceNation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1074, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.ShellPriceSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._ShellPrice", 
    "gui.server_events.modifiers._BuyPriceSet"
  ]
}

### gui.server_events.modifiers.TradeInModifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

### gui.server_events.modifiers.VehPriceAll

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

### gui.server_events.modifiers.VehPriceCond

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT_PRICE_MULT", 
    "_getConditionResult", 
    "_getRequestCriteria", 
    "_parse"
  ], 
  "bases": [
    "gui.server_events.modifiers._VehiclePrice", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

### gui.server_events.modifiers.VehPriceCond._getConditionResult

- Kind: method
- Signature: (self, goldPriceMult, creditsPriceMult, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.VehPriceCond", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "goldPriceMult", 
      "creditsPriceMult", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.VehPriceCond._getRequestCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.VehPriceCond", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.VehPriceCond._parse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.VehPriceCond", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.VehPriceMul

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getMultName"
  ], 
  "bases": [
    "gui.server_events.modifiers._VehiclePrice", 
    "gui.server_events.modifiers._BuyPriceMul"
  ]
}

### gui.server_events.modifiers.VehPriceMul._getMultName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.VehPriceMul", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.VehPriceNation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

### gui.server_events.modifiers.VehPriceSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._VehiclePrice", 
    "gui.server_events.modifiers._BuyPriceSet"
  ]
}

### gui.server_events.modifiers.VehRentPriceAll

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

### gui.server_events.modifiers.VehRentPriceCond

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getConditionResult"
  ], 
  "bases": [
    "gui.server_events.modifiers.VehPriceCond", 
    "gui.server_events.modifiers._VehicleRentPrice", 
    "gui.server_events.modifiers._RentPriceMul"
  ]
}

### gui.server_events.modifiers.VehRentPriceCond._getConditionResult

- Kind: method
- Signature: (self, goldPriceMult, creditsPriceMult, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.VehRentPriceCond", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "goldPriceMult", 
      "creditsPriceMult", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.VehRentPriceMul

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers.VehPriceMul", 
    "gui.server_events.modifiers._VehicleRentPrice", 
    "gui.server_events.modifiers._RentPriceMul"
  ]
}

### gui.server_events.modifiers.VehRentPriceNation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.modifiers._ItemsPriceAll"
  ]
}

### gui.server_events.modifiers.VehRentPriceSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "MAX_RENT_PACKAGES_COUNT", 
    "_getMultName", 
    "_getParamName", 
    "_parse", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._VehicleRentPrice", 
    "gui.server_events.modifiers._RentPriceSet"
  ]
}

### gui.server_events.modifiers.VehRentPriceSet._getMultName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.VehRentPriceSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.VehRentPriceSet._getParamName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.VehRentPriceSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.VehRentPriceSet._parse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.VehRentPriceSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.VehRentPriceSet.packDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.VehRentPriceSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sorting"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.VehSellPriceSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT_PRICE_MULT", 
    "_getMultName", 
    "_parse", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._VehiclePrice", 
    "gui.server_events.modifiers._SellPriceMul"
  ]
}

### gui.server_events.modifiers.VehSellPriceSet._getMultName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.VehSellPriceSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.VehSellPriceSet._parse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.VehSellPriceSet", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.VehSellPriceSet.packDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers.VehSellPriceSet", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sorting"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ActionDiscountValue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ActionDiscountValue(discountName, discountValue, discountType)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "discountName", 
    "discountType", 
    "discountValue"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.server_events.modifiers._ActionDiscountValue._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ActionDiscountValue", 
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

### gui.server_events.modifiers._ActionDiscountValue._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ActionDiscountValue object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ActionDiscountValue", 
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

### gui.server_events.modifiers._ActionDiscountValue._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ActionDiscountValue object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ActionDiscountValue", 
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

### gui.server_events.modifiers._ActionDiscountValue.discountName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.modifiers._ActionDiscountValue"
}

### gui.server_events.modifiers._ActionDiscountValue.discountType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.modifiers._ActionDiscountValue"
}

### gui.server_events.modifiers._ActionDiscountValue.discountValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.modifiers._ActionDiscountValue"
}

### gui.server_events.modifiers._BoosterPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getMultName", 
    "_getParamName", 
    "_getParamPattern", 
    "_getRequestCriteria", 
    "_makeResultItem", 
    "getValues", 
    "goodiesCache", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._DiscountsListAction", 
    "gui.server_events.modifiers._PriceOpAbstract"
  ]
}

### gui.server_events.modifiers._BoosterPrice._getMultName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._BoosterPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._BoosterPrice._getParamName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._BoosterPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._BoosterPrice._getParamPattern

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._BoosterPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._BoosterPrice._getRequestCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._BoosterPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._BoosterPrice._makeResultItem

- Kind: method
- Signature: (self, strBoosterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._BoosterPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "strBoosterID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._BoosterPrice.getValues

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._BoosterPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._BoosterPrice.packDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._BoosterPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sorting"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._BuyPriceMul

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getDiscountParams"
  ], 
  "bases": [
    "gui.server_events.modifiers._PriceOpAbstract"
  ]
}

### gui.server_events.modifiers._BuyPriceMul._getDiscountParams

- Kind: method
- Signature: (self, item, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._BuyPriceMul", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._BuyPriceSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getDiscountParams"
  ], 
  "bases": [
    "gui.server_events.modifiers._PriceOpAbstract"
  ]
}

### gui.server_events.modifiers._BuyPriceSet._getDiscountParams

- Kind: method
- Signature: (self, item, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._BuyPriceSet", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._C11nPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getParamName", 
    "_getParamPattern", 
    "_parse", 
    "itemsCache"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPrice"
  ]
}

### gui.server_events.modifiers._C11nPrice._getParamName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._C11nPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._C11nPrice._getParamPattern

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._C11nPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._C11nPrice._parse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._C11nPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._COMMON_CRITERIA

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_protector", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_conditions", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
}

### gui.server_events.modifiers._DT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "MULTIPLIER", 
    "PERCENT", 
    "TRADE_IN_PERCENT", 
    "XP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.server_events.modifiers._DiscountsListAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT_PRICE_MULT", 
    "_getMultName", 
    "_getParamName", 
    "_getParamPattern", 
    "_makeResultItem", 
    "_parse", 
    "getDefaultDiscountType", 
    "getDefaultParamValue", 
    "getValues"
  ], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

### gui.server_events.modifiers._DiscountsListAction._getMultName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._DiscountsListAction._getParamName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._DiscountsListAction._getParamPattern

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._DiscountsListAction._makeResultItem

- Kind: method
- Signature: (self, paramValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._DiscountsListAction._parse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._DiscountsListAction.getDefaultDiscountType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._DiscountsListAction.getDefaultParamValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._DiscountsListAction.getValues

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._DiscountsListAction", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._EquipmentPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_makeResultItem"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPrice"
  ]
}

### gui.server_events.modifiers._EquipmentPrice._makeResultItem

- Kind: method
- Signature: (self, eqName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._EquipmentPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eqName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ItemsPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMultName", 
    "_getParamName", 
    "_getParamPattern", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._DiscountsListAction", 
    "gui.server_events.modifiers._PriceOpAbstract"
  ]
}

### gui.server_events.modifiers._ItemsPrice._getMultName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ItemsPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ItemsPrice._getParamName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ItemsPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ItemsPrice._getParamPattern

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ItemsPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ItemsPrice.packDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ItemsPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sorting"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ItemsPriceAll

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DEFAULT_PRICE_MULT", 
    "_getConditionResult", 
    "_getCreditsMultName", 
    "_getGoldMultName", 
    "_getNationName", 
    "_getRequestCriteria", 
    "_packMultiplier", 
    "_parse", 
    "getValues", 
    "itemsCache", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

### gui.server_events.modifiers._ItemsPriceAll._getConditionResult

- Kind: method
- Signature: (self, nation, goldPriceMult, creditsPriceMult, criteria)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "nation", 
      "goldPriceMult", 
      "creditsPriceMult", 
      "criteria"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ItemsPriceAll._getCreditsMultName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ItemsPriceAll._getGoldMultName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ItemsPriceAll._getNationName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ItemsPriceAll._getRequestCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ItemsPriceAll._packMultiplier

- Kind: method
- Signature: (self, multName, multVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "multName", 
      "multVal"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ItemsPriceAll._parse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ItemsPriceAll.getValues

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ItemsPriceAll.packDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ItemsPriceAll", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sorting"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._MULTIPLIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.modifiers._OptDevicePrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_makeResultItem"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPrice"
  ]
}

### gui.server_events.modifiers._OptDevicePrice._makeResultItem

- Kind: method
- Signature: (self, devName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._OptDevicePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "devName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 656, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ParamContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ParamContext__currency", 
    "_ParamContext__isMultiplier", 
    "_ParamContext__name", 
    "_ParamContext__value", 
    "getCurrency", 
    "getName", 
    "getValue", 
    "hasCurrency", 
    "isMultiplier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.modifiers._ParamContext.getCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ParamContext.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ParamContext.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ParamContext.hasCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ParamContext.isMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ParamContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._PriceOpAbstract

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getDiscountParams", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.modifiers._PriceOpAbstract._getDiscountParams

- Kind: method
- Signature: (self, item, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._PriceOpAbstract", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._RentPriceMul

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getDiscountParams"
  ], 
  "bases": [
    "gui.server_events.modifiers._PriceOpAbstract"
  ]
}

### gui.server_events.modifiers._RentPriceMul._getDiscountParams

- Kind: method
- Signature: (self, item, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._RentPriceMul", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._RentPriceSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getRentDiscountParams"
  ], 
  "bases": [
    "gui.server_events.modifiers._PriceOpAbstract"
  ]
}

### gui.server_events.modifiers._RentPriceSet._getRentDiscountParams

- Kind: method
- Signature: (self, item, package, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._RentPriceSet", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "package", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._SellPriceMul

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getDiscountParams"
  ], 
  "bases": [
    "gui.server_events.modifiers._PriceOpAbstract"
  ]
}

### gui.server_events.modifiers._SellPriceMul._getDiscountParams

- Kind: method
- Signature: (self, item, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._SellPriceMul", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ShellPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getParamName", 
    "_getParamPattern", 
    "_makeResultItem"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPrice"
  ]
}

### gui.server_events.modifiers._ShellPrice._getParamName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ShellPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ShellPrice._getParamPattern

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ShellPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._ShellPrice._makeResultItem

- Kind: method
- Signature: (self, shellName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._ShellPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shellName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._SplitByCurrency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getDefaultParamValue", 
    "getParamName", 
    "setParamName", 
    "splitModifiers"
  ], 
  "bases": [
    "gui.server_events.modifiers.ActionModifier"
  ]
}

### gui.server_events.modifiers._SplitByCurrency.getDefaultParamValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._SplitByCurrency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._SplitByCurrency.getParamName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._SplitByCurrency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._SplitByCurrency.setParamName

- Kind: method
- Signature: (self, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._SplitByCurrency", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._SplitByCurrency.splitModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._SplitByCurrency", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._VEH_TYPE_IDX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.modifiers._VEH_TYPE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.modifiers._VehiclePrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getParamName", 
    "_getParamPattern", 
    "_makeResultItem", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._ItemsPrice"
  ]
}

### gui.server_events.modifiers._VehiclePrice._getParamName

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._VehiclePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._VehiclePrice._getParamPattern

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._VehiclePrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._VehiclePrice._makeResultItem

- Kind: method
- Signature: (self, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._VehiclePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._VehiclePrice.packDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._VehiclePrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sorting"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._VehicleRentPrice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_parse", 
    "getValues", 
    "packDiscounts"
  ], 
  "bases": [
    "gui.server_events.modifiers._VehiclePrice"
  ]
}

### gui.server_events.modifiers._VehicleRentPrice._parse

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._VehicleRentPrice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._VehicleRentPrice.getValues

- Kind: method
- Signature: (self, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._VehicleRentPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._VehicleRentPrice.packDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.modifiers._VehicleRentPrice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sorting"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._freeze

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._getDiscountByMultiplier

- Kind: function
- Signature: (mult, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mult", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._getDiscountByValue

- Kind: function
- Signature: (value, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._getPercentDiscountByMultiplier

- Kind: function
- Signature: (mult, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "mult", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._getPercentDiscountByValue

- Kind: function
- Signature: (value, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers._prepareVehData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehsList", 
      "discounts"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.abstractmethod

- Kind: function
- Signature: (funcobj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "funcobj"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/abc.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.bwr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.modifiers.clearModifiersCache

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
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.compareModifiers

- Kind: function
- Signature: (modName1, modName2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "modName1", 
      "modName2"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.defaultdict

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

### gui.server_events.modifiers.getActionPrc

- Kind: function
- Signature: (price, defaultPrice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "price", 
      "defaultPrice"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/economics.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.getModifierObj

- Kind: function
- Signature: (name, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "name", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/modifiers.py", 
    "first_line": 1682, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.makeRentID

- Kind: function
- Signature: (rentType, packageID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "rentType", 
      "packageID"
    ], 
    "code_flags": 8259, 
    "defaults": [], 
    "filename": "scripts/common/rent_common.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.modifiers.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.server_events.modifiers.ABCMeta — DECLARES_METHOD → gui.server_events.modifiers.ABCMeta._dump_registry (Runtime class dictionary)
- gui.server_events.modifiers.ABCMeta — DECLARES_METHOD → gui.server_events.modifiers.ABCMeta.register (Runtime class dictionary)
- gui.server_events.modifiers.ABCMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- gui.server_events.modifiers.ACTION_MODIFIER_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.modifiers.ACTION_SECTION_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier._calcDiscountValue (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier._calculateDiscount (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier._parse (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier.getDefaultDiscountType (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier.getDefaultParamValue (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier.getItemType (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier.getName (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier.getParamName (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier.getParamValue (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier.getParams (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier.getSection (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier.getType (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier.getValues (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier.parse (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier.splitModifiers (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — DECLARES_METHOD → gui.server_events.modifiers.ActionModifier.update (Runtime class dictionary)
- gui.server_events.modifiers.ActionModifier — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.modifiers.BoosterPriceMul — DECLARES_METHOD → gui.server_events.modifiers.BoosterPriceMul._getMultName (Runtime class dictionary)
- gui.server_events.modifiers.BoosterPriceMul — INHERITS → gui.server_events.modifiers._BoosterPrice (Runtime class __bases__)
- gui.server_events.modifiers.BoosterPriceMul — INHERITS → gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.BoosterPriceSet — INHERITS → gui.server_events.modifiers._BoosterPrice (Runtime class __bases__)
- gui.server_events.modifiers.BoosterPriceSet — INHERITS → gui.server_events.modifiers._BuyPriceSet (Runtime class __bases__)
- gui.server_events.modifiers.BoostersPriceAll — DECLARES_METHOD → gui.server_events.modifiers.BoostersPriceAll._getConditionResult (Runtime class dictionary)
- gui.server_events.modifiers.BoostersPriceAll — DECLARES_METHOD → gui.server_events.modifiers.BoostersPriceAll._getRequestCriteria (Runtime class dictionary)
- gui.server_events.modifiers.BoostersPriceAll — DECLARES_METHOD → gui.server_events.modifiers.BoostersPriceAll.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.BoostersPriceAll — INHERITS → gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.C11nPriceGroupPriceAll — DECLARES_METHOD → gui.server_events.modifiers.C11nPriceGroupPriceAll.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.C11nPriceGroupPriceAll — INHERITS → gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.C11nPriceGroupPriceByTagMul — DECLARES_METHOD → gui.server_events.modifiers.C11nPriceGroupPriceByTagMul._getParamName (Runtime class dictionary)
- gui.server_events.modifiers.C11nPriceGroupPriceByTagMul — DECLARES_METHOD → gui.server_events.modifiers.C11nPriceGroupPriceByTagMul._getParamPattern (Runtime class dictionary)
- gui.server_events.modifiers.C11nPriceGroupPriceByTagMul — DECLARES_METHOD → gui.server_events.modifiers.C11nPriceGroupPriceByTagMul._parse (Runtime class dictionary)
- gui.server_events.modifiers.C11nPriceGroupPriceByTagMul — INHERITS → gui.server_events.modifiers.C11nPriceGroupPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.C11nPriceGroupPriceMul — DECLARES_METHOD → gui.server_events.modifiers.C11nPriceGroupPriceMul._getMultName (Runtime class dictionary)
- gui.server_events.modifiers.C11nPriceGroupPriceMul — INHERITS → gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.C11nPriceGroupPriceMul — INHERITS → gui.server_events.modifiers._C11nPrice (Runtime class __bases__)
- gui.server_events.modifiers.C11nPriceGroupPriceSet — INHERITS → gui.server_events.modifiers._BuyPriceSet (Runtime class __bases__)
- gui.server_events.modifiers.C11nPriceGroupPriceSet — INHERITS → gui.server_events.modifiers._C11nPrice (Runtime class __bases__)
- gui.server_events.modifiers.CONST_CONTAINER — DECLARES_METHOD → gui.server_events.modifiers.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.server_events.modifiers.CONST_CONTAINER — DECLARES_METHOD → gui.server_events.modifiers.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.server_events.modifiers.CONST_CONTAINER — DECLARES_METHOD → gui.server_events.modifiers.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.server_events.modifiers.CONST_CONTAINER — DECLARES_METHOD → gui.server_events.modifiers.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.server_events.modifiers.CONST_CONTAINER — DECLARES_METHOD → gui.server_events.modifiers.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.server_events.modifiers.CONST_CONTAINER — DECLARES_METHOD → gui.server_events.modifiers.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.server_events.modifiers.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.modifiers.Currency — DECLARES_METHOD → gui.server_events.modifiers.Currency.convertExternal (Runtime class dictionary)
- gui.server_events.modifiers.Currency — DECLARES_METHOD → gui.server_events.modifiers.Currency.currencyExternalName (Runtime class dictionary)
- gui.server_events.modifiers.Currency — DECLARES_METHOD → gui.server_events.modifiers.Currency.currencyInternalName (Runtime class dictionary)
- gui.server_events.modifiers.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.modifiers.EconomicsMul — DECLARES_METHOD → gui.server_events.modifiers.EconomicsMul._calcCustomizationDiscountValue (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsMul — DECLARES_METHOD → gui.server_events.modifiers.EconomicsMul._calcDiscountValue (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsMul — DECLARES_METHOD → gui.server_events.modifiers.EconomicsMul._makeParamCtx (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsMul — INHERITS → gui.server_events.modifiers.EconomicsSet (Runtime class __bases__)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet._calcCustomizationDiscountValue (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet._calculateDiscount (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet._calculateModifier (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet._extractCurrency (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet._makeParamCtx (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet._parse (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.getParamName (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.getParamValue (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.getValues (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerBerthsPrices (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerChangeRoleCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerClanCreationCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerCreditsDropSkillsCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerCreditsTankmanCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerExchangeRate (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerExchangeRateForShellsAndEqs (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerFreeXPConversionDiscrecity (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerFreeXPToTManXPRate (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerGoldDropSkillsCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerGoldTankmanCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerPaidDeluxeRemovalCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerPaidRemovalCost (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket1 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket14 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket180 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket3 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket30 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket360 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket7 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerPremiumPacket90 (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerSlotsPrices (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerTradeInSellPriceFactor (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.handlerWinXPFactorMode (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — DECLARES_METHOD → gui.server_events.modifiers.EconomicsSet.splitModifiers (Runtime class dictionary)
- gui.server_events.modifiers.EconomicsSet — INHERITS → gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers.EquipmentPriceAll — DECLARES_METHOD → gui.server_events.modifiers.EquipmentPriceAll._getRequestCriteria (Runtime class dictionary)
- gui.server_events.modifiers.EquipmentPriceAll — INHERITS → gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.EquipmentPriceAll — INHERITS → gui.server_events.modifiers._SplitByCurrency (Runtime class __bases__)
- gui.server_events.modifiers.EquipmentPriceMul — DECLARES_METHOD → gui.server_events.modifiers.EquipmentPriceMul._getMultName (Runtime class dictionary)
- gui.server_events.modifiers.EquipmentPriceMul — INHERITS → gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.EquipmentPriceMul — INHERITS → gui.server_events.modifiers._EquipmentPrice (Runtime class __bases__)
- gui.server_events.modifiers.EquipmentPriceSet — INHERITS → gui.server_events.modifiers._BuyPriceSet (Runtime class __bases__)
- gui.server_events.modifiers.EquipmentPriceSet — INHERITS → gui.server_events.modifiers._EquipmentPrice (Runtime class __bases__)
- gui.server_events.modifiers.EventStateModifier — DECLARES_METHOD → gui.server_events.modifiers.EventStateModifier.getState (Runtime class dictionary)
- gui.server_events.modifiers.EventStateModifier — INHERITS → gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.modifiers.IGoodiesCache — DECLARES_METHOD → gui.server_events.modifiers.IGoodiesCache.clear (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache — DECLARES_METHOD → gui.server_events.modifiers.IGoodiesCache.fini (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache — DECLARES_METHOD → gui.server_events.modifiers.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache — DECLARES_METHOD → gui.server_events.modifiers.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache — DECLARES_METHOD → gui.server_events.modifiers.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache — DECLARES_METHOD → gui.server_events.modifiers.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache — DECLARES_METHOD → gui.server_events.modifiers.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache — DECLARES_METHOD → gui.server_events.modifiers.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache — DECLARES_METHOD → gui.server_events.modifiers.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache — DECLARES_METHOD → gui.server_events.modifiers.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache — DECLARES_METHOD → gui.server_events.modifiers.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache — DECLARES_METHOD → gui.server_events.modifiers.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache — DECLARES_METHOD → gui.server_events.modifiers.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache — DECLARES_METHOD → gui.server_events.modifiers.IGoodiesCache.init (Runtime class dictionary)
- gui.server_events.modifiers.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.server_events.modifiers.IItemsCache — DECLARES_METHOD → gui.server_events.modifiers.IItemsCache.fini (Runtime class dictionary)
- gui.server_events.modifiers.IItemsCache — DECLARES_METHOD → gui.server_events.modifiers.IItemsCache.init (Runtime class dictionary)
- gui.server_events.modifiers.IItemsCache — DECLARES_METHOD → gui.server_events.modifiers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.server_events.modifiers.IItemsCache — DECLARES_METHOD → gui.server_events.modifiers.IItemsCache.update (Runtime class dictionary)
- gui.server_events.modifiers.IItemsCache — DECLARES_PROPERTY → gui.server_events.modifiers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.server_events.modifiers.IItemsCache — DECLARES_PROPERTY → gui.server_events.modifiers.IItemsCache.items (Runtime property descriptor)
- gui.server_events.modifiers.IItemsCache — DECLARES_PROPERTY → gui.server_events.modifiers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.server_events.modifiers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.server_events.modifiers.LobbyHeaderTabCounterModifier — DECLARES_METHOD → gui.server_events.modifiers.LobbyHeaderTabCounterModifier.getAlias (Runtime class dictionary)
- gui.server_events.modifiers.LobbyHeaderTabCounterModifier — DECLARES_METHOD → gui.server_events.modifiers.LobbyHeaderTabCounterModifier.getCounterValue (Runtime class dictionary)
- gui.server_events.modifiers.LobbyHeaderTabCounterModifier — INHERITS → gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers.MarathonEventModifier — INHERITS → gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers.OptDevicePriceAll — DECLARES_METHOD → gui.server_events.modifiers.OptDevicePriceAll._getRequestCriteria (Runtime class dictionary)
- gui.server_events.modifiers.OptDevicePriceAll — INHERITS → gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.OptDevicePriceAll — INHERITS → gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.OptDevicePriceMul — DECLARES_METHOD → gui.server_events.modifiers.OptDevicePriceMul._getMultName (Runtime class dictionary)
- gui.server_events.modifiers.OptDevicePriceMul — INHERITS → gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.OptDevicePriceMul — INHERITS → gui.server_events.modifiers._OptDevicePrice (Runtime class __bases__)
- gui.server_events.modifiers.OptDevicePriceSet — INHERITS → gui.server_events.modifiers._BuyPriceSet (Runtime class __bases__)
- gui.server_events.modifiers.OptDevicePriceSet — INHERITS → gui.server_events.modifiers._OptDevicePrice (Runtime class __bases__)
- gui.server_events.modifiers.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.modifiers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.modifiers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.modifiers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.modifiers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.modifiers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.modifiers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA — DECLARES_METHOD → gui.server_events.modifiers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.server_events.modifiers.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.modifiers.ReferralModifier — INHERITS → gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers.ShellPriceAll — DECLARES_METHOD → gui.server_events.modifiers.ShellPriceAll._getRequestCriteria (Runtime class dictionary)
- gui.server_events.modifiers.ShellPriceAll — INHERITS → gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.ShellPriceAll — INHERITS → gui.server_events.modifiers._SplitByCurrency (Runtime class __bases__)
- gui.server_events.modifiers.ShellPriceMul — DECLARES_METHOD → gui.server_events.modifiers.ShellPriceMul._getMultName (Runtime class dictionary)
- gui.server_events.modifiers.ShellPriceMul — INHERITS → gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.ShellPriceMul — INHERITS → gui.server_events.modifiers._ShellPrice (Runtime class __bases__)
- gui.server_events.modifiers.ShellPriceNation — DECLARES_METHOD → gui.server_events.modifiers.ShellPriceNation.splitModifiers (Runtime class dictionary)
- gui.server_events.modifiers.ShellPriceNation — INHERITS → gui.server_events.modifiers.ShellPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.ShellPriceSet — INHERITS → gui.server_events.modifiers._BuyPriceSet (Runtime class __bases__)
- gui.server_events.modifiers.ShellPriceSet — INHERITS → gui.server_events.modifiers._ShellPrice (Runtime class __bases__)
- gui.server_events.modifiers.TradeInModifier — INHERITS → gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceAll — INHERITS → gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceCond — DECLARES_METHOD → gui.server_events.modifiers.VehPriceCond._getConditionResult (Runtime class dictionary)
- gui.server_events.modifiers.VehPriceCond — DECLARES_METHOD → gui.server_events.modifiers.VehPriceCond._getRequestCriteria (Runtime class dictionary)
- gui.server_events.modifiers.VehPriceCond — DECLARES_METHOD → gui.server_events.modifiers.VehPriceCond._parse (Runtime class dictionary)
- gui.server_events.modifiers.VehPriceCond — INHERITS → gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceCond — INHERITS → gui.server_events.modifiers._VehiclePrice (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceMul — DECLARES_METHOD → gui.server_events.modifiers.VehPriceMul._getMultName (Runtime class dictionary)
- gui.server_events.modifiers.VehPriceMul — INHERITS → gui.server_events.modifiers._BuyPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceMul — INHERITS → gui.server_events.modifiers._VehiclePrice (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceNation — INHERITS → gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceSet — INHERITS → gui.server_events.modifiers._BuyPriceSet (Runtime class __bases__)
- gui.server_events.modifiers.VehPriceSet — INHERITS → gui.server_events.modifiers._VehiclePrice (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceAll — INHERITS → gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceCond — DECLARES_METHOD → gui.server_events.modifiers.VehRentPriceCond._getConditionResult (Runtime class dictionary)
- gui.server_events.modifiers.VehRentPriceCond — INHERITS → gui.server_events.modifiers.VehPriceCond (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceCond — INHERITS → gui.server_events.modifiers._RentPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceCond — INHERITS → gui.server_events.modifiers._VehicleRentPrice (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceMul — INHERITS → gui.server_events.modifiers.VehPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceMul — INHERITS → gui.server_events.modifiers._RentPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceMul — INHERITS → gui.server_events.modifiers._VehicleRentPrice (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceNation — INHERITS → gui.server_events.modifiers._ItemsPriceAll (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceSet — DECLARES_METHOD → gui.server_events.modifiers.VehRentPriceSet._getMultName (Runtime class dictionary)
- gui.server_events.modifiers.VehRentPriceSet — DECLARES_METHOD → gui.server_events.modifiers.VehRentPriceSet._getParamName (Runtime class dictionary)
- gui.server_events.modifiers.VehRentPriceSet — DECLARES_METHOD → gui.server_events.modifiers.VehRentPriceSet._parse (Runtime class dictionary)
- gui.server_events.modifiers.VehRentPriceSet — DECLARES_METHOD → gui.server_events.modifiers.VehRentPriceSet.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.VehRentPriceSet — INHERITS → gui.server_events.modifiers._RentPriceSet (Runtime class __bases__)
- gui.server_events.modifiers.VehRentPriceSet — INHERITS → gui.server_events.modifiers._VehicleRentPrice (Runtime class __bases__)
- gui.server_events.modifiers.VehSellPriceSet — DECLARES_METHOD → gui.server_events.modifiers.VehSellPriceSet._getMultName (Runtime class dictionary)
- gui.server_events.modifiers.VehSellPriceSet — DECLARES_METHOD → gui.server_events.modifiers.VehSellPriceSet._parse (Runtime class dictionary)
- gui.server_events.modifiers.VehSellPriceSet — DECLARES_METHOD → gui.server_events.modifiers.VehSellPriceSet.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers.VehSellPriceSet — INHERITS → gui.server_events.modifiers._SellPriceMul (Runtime class __bases__)
- gui.server_events.modifiers.VehSellPriceSet — INHERITS → gui.server_events.modifiers._VehiclePrice (Runtime class __bases__)
- gui.server_events.modifiers._ActionDiscountValue — DECLARES_METHOD → gui.server_events.modifiers._ActionDiscountValue._asdict (Runtime class dictionary)
- gui.server_events.modifiers._ActionDiscountValue — DECLARES_METHOD → gui.server_events.modifiers._ActionDiscountValue._make (Runtime class dictionary)
- gui.server_events.modifiers._ActionDiscountValue — DECLARES_METHOD → gui.server_events.modifiers._ActionDiscountValue._replace (Runtime class dictionary)
- gui.server_events.modifiers._ActionDiscountValue — DECLARES_PROPERTY → gui.server_events.modifiers._ActionDiscountValue.discountName (Runtime property descriptor)
- gui.server_events.modifiers._ActionDiscountValue — DECLARES_PROPERTY → gui.server_events.modifiers._ActionDiscountValue.discountType (Runtime property descriptor)
- gui.server_events.modifiers._ActionDiscountValue — DECLARES_PROPERTY → gui.server_events.modifiers._ActionDiscountValue.discountValue (Runtime property descriptor)
- gui.server_events.modifiers._ActionDiscountValue — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.server_events.modifiers._BoosterPrice — DECLARES_METHOD → gui.server_events.modifiers._BoosterPrice._getMultName (Runtime class dictionary)
- gui.server_events.modifiers._BoosterPrice — DECLARES_METHOD → gui.server_events.modifiers._BoosterPrice._getParamName (Runtime class dictionary)
- gui.server_events.modifiers._BoosterPrice — DECLARES_METHOD → gui.server_events.modifiers._BoosterPrice._getParamPattern (Runtime class dictionary)
- gui.server_events.modifiers._BoosterPrice — DECLARES_METHOD → gui.server_events.modifiers._BoosterPrice._getRequestCriteria (Runtime class dictionary)
- gui.server_events.modifiers._BoosterPrice — DECLARES_METHOD → gui.server_events.modifiers._BoosterPrice._makeResultItem (Runtime class dictionary)
- gui.server_events.modifiers._BoosterPrice — DECLARES_METHOD → gui.server_events.modifiers._BoosterPrice.getValues (Runtime class dictionary)
- gui.server_events.modifiers._BoosterPrice — DECLARES_METHOD → gui.server_events.modifiers._BoosterPrice.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers._BoosterPrice — INHERITS → gui.server_events.modifiers._DiscountsListAction (Runtime class __bases__)
- gui.server_events.modifiers._BoosterPrice — INHERITS → gui.server_events.modifiers._PriceOpAbstract (Runtime class __bases__)
- gui.server_events.modifiers._BuyPriceMul — DECLARES_METHOD → gui.server_events.modifiers._BuyPriceMul._getDiscountParams (Runtime class dictionary)
- gui.server_events.modifiers._BuyPriceMul — INHERITS → gui.server_events.modifiers._PriceOpAbstract (Runtime class __bases__)
- gui.server_events.modifiers._BuyPriceSet — DECLARES_METHOD → gui.server_events.modifiers._BuyPriceSet._getDiscountParams (Runtime class dictionary)
- gui.server_events.modifiers._BuyPriceSet — INHERITS → gui.server_events.modifiers._PriceOpAbstract (Runtime class __bases__)
- gui.server_events.modifiers._C11nPrice — DECLARES_METHOD → gui.server_events.modifiers._C11nPrice._getParamName (Runtime class dictionary)
- gui.server_events.modifiers._C11nPrice — DECLARES_METHOD → gui.server_events.modifiers._C11nPrice._getParamPattern (Runtime class dictionary)
- gui.server_events.modifiers._C11nPrice — DECLARES_METHOD → gui.server_events.modifiers._C11nPrice._parse (Runtime class dictionary)
- gui.server_events.modifiers._C11nPrice — INHERITS → gui.server_events.modifiers._ItemsPrice (Runtime class __bases__)
- gui.server_events.modifiers._DT — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.server_events.modifiers._DiscountsListAction — DECLARES_METHOD → gui.server_events.modifiers._DiscountsListAction._getMultName (Runtime class dictionary)
- gui.server_events.modifiers._DiscountsListAction — DECLARES_METHOD → gui.server_events.modifiers._DiscountsListAction._getParamName (Runtime class dictionary)
- gui.server_events.modifiers._DiscountsListAction — DECLARES_METHOD → gui.server_events.modifiers._DiscountsListAction._getParamPattern (Runtime class dictionary)
- gui.server_events.modifiers._DiscountsListAction — DECLARES_METHOD → gui.server_events.modifiers._DiscountsListAction._makeResultItem (Runtime class dictionary)
- gui.server_events.modifiers._DiscountsListAction — DECLARES_METHOD → gui.server_events.modifiers._DiscountsListAction._parse (Runtime class dictionary)
- gui.server_events.modifiers._DiscountsListAction — DECLARES_METHOD → gui.server_events.modifiers._DiscountsListAction.getDefaultDiscountType (Runtime class dictionary)
- gui.server_events.modifiers._DiscountsListAction — DECLARES_METHOD → gui.server_events.modifiers._DiscountsListAction.getDefaultParamValue (Runtime class dictionary)
- gui.server_events.modifiers._DiscountsListAction — DECLARES_METHOD → gui.server_events.modifiers._DiscountsListAction.getValues (Runtime class dictionary)
- gui.server_events.modifiers._DiscountsListAction — INHERITS → gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers._EquipmentPrice — DECLARES_METHOD → gui.server_events.modifiers._EquipmentPrice._makeResultItem (Runtime class dictionary)
- gui.server_events.modifiers._EquipmentPrice — INHERITS → gui.server_events.modifiers._ItemsPrice (Runtime class __bases__)
- gui.server_events.modifiers._ItemsPriceAll — DECLARES_METHOD → gui.server_events.modifiers._ItemsPriceAll._getConditionResult (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll — DECLARES_METHOD → gui.server_events.modifiers._ItemsPriceAll._getCreditsMultName (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll — DECLARES_METHOD → gui.server_events.modifiers._ItemsPriceAll._getGoldMultName (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll — DECLARES_METHOD → gui.server_events.modifiers._ItemsPriceAll._getNationName (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll — DECLARES_METHOD → gui.server_events.modifiers._ItemsPriceAll._getRequestCriteria (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll — DECLARES_METHOD → gui.server_events.modifiers._ItemsPriceAll._packMultiplier (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll — DECLARES_METHOD → gui.server_events.modifiers._ItemsPriceAll._parse (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll — DECLARES_METHOD → gui.server_events.modifiers._ItemsPriceAll.getValues (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll — DECLARES_METHOD → gui.server_events.modifiers._ItemsPriceAll.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPriceAll — INHERITS → gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers._ItemsPrice — DECLARES_METHOD → gui.server_events.modifiers._ItemsPrice._getMultName (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPrice — DECLARES_METHOD → gui.server_events.modifiers._ItemsPrice._getParamName (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPrice — DECLARES_METHOD → gui.server_events.modifiers._ItemsPrice._getParamPattern (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPrice — DECLARES_METHOD → gui.server_events.modifiers._ItemsPrice.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers._ItemsPrice — INHERITS → gui.server_events.modifiers._DiscountsListAction (Runtime class __bases__)
- gui.server_events.modifiers._ItemsPrice — INHERITS → gui.server_events.modifiers._PriceOpAbstract (Runtime class __bases__)
- gui.server_events.modifiers._OptDevicePrice — DECLARES_METHOD → gui.server_events.modifiers._OptDevicePrice._makeResultItem (Runtime class dictionary)
- gui.server_events.modifiers._OptDevicePrice — INHERITS → gui.server_events.modifiers._ItemsPrice (Runtime class __bases__)
- gui.server_events.modifiers._ParamContext — DECLARES_METHOD → gui.server_events.modifiers._ParamContext.getCurrency (Runtime class dictionary)
- gui.server_events.modifiers._ParamContext — DECLARES_METHOD → gui.server_events.modifiers._ParamContext.getName (Runtime class dictionary)
- gui.server_events.modifiers._ParamContext — DECLARES_METHOD → gui.server_events.modifiers._ParamContext.getValue (Runtime class dictionary)
- gui.server_events.modifiers._ParamContext — DECLARES_METHOD → gui.server_events.modifiers._ParamContext.hasCurrency (Runtime class dictionary)
- gui.server_events.modifiers._ParamContext — DECLARES_METHOD → gui.server_events.modifiers._ParamContext.isMultiplier (Runtime class dictionary)
- gui.server_events.modifiers._ParamContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.modifiers._PriceOpAbstract — DECLARES_METHOD → gui.server_events.modifiers._PriceOpAbstract._getDiscountParams (Runtime class dictionary)
- gui.server_events.modifiers._PriceOpAbstract — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.modifiers._RentPriceMul — DECLARES_METHOD → gui.server_events.modifiers._RentPriceMul._getDiscountParams (Runtime class dictionary)
- gui.server_events.modifiers._RentPriceMul — INHERITS → gui.server_events.modifiers._PriceOpAbstract (Runtime class __bases__)
- gui.server_events.modifiers._RentPriceSet — DECLARES_METHOD → gui.server_events.modifiers._RentPriceSet._getRentDiscountParams (Runtime class dictionary)
- gui.server_events.modifiers._RentPriceSet — INHERITS → gui.server_events.modifiers._PriceOpAbstract (Runtime class __bases__)
- gui.server_events.modifiers._SellPriceMul — DECLARES_METHOD → gui.server_events.modifiers._SellPriceMul._getDiscountParams (Runtime class dictionary)
- gui.server_events.modifiers._SellPriceMul — INHERITS → gui.server_events.modifiers._PriceOpAbstract (Runtime class __bases__)
- gui.server_events.modifiers._ShellPrice — DECLARES_METHOD → gui.server_events.modifiers._ShellPrice._getParamName (Runtime class dictionary)
- gui.server_events.modifiers._ShellPrice — DECLARES_METHOD → gui.server_events.modifiers._ShellPrice._getParamPattern (Runtime class dictionary)
- gui.server_events.modifiers._ShellPrice — DECLARES_METHOD → gui.server_events.modifiers._ShellPrice._makeResultItem (Runtime class dictionary)
- gui.server_events.modifiers._ShellPrice — INHERITS → gui.server_events.modifiers._ItemsPrice (Runtime class __bases__)
- gui.server_events.modifiers._SplitByCurrency — DECLARES_METHOD → gui.server_events.modifiers._SplitByCurrency.getDefaultParamValue (Runtime class dictionary)
- gui.server_events.modifiers._SplitByCurrency — DECLARES_METHOD → gui.server_events.modifiers._SplitByCurrency.getParamName (Runtime class dictionary)
- gui.server_events.modifiers._SplitByCurrency — DECLARES_METHOD → gui.server_events.modifiers._SplitByCurrency.setParamName (Runtime class dictionary)
- gui.server_events.modifiers._SplitByCurrency — DECLARES_METHOD → gui.server_events.modifiers._SplitByCurrency.splitModifiers (Runtime class dictionary)
- gui.server_events.modifiers._SplitByCurrency — INHERITS → gui.server_events.modifiers.ActionModifier (Runtime class __bases__)
- gui.server_events.modifiers._VehiclePrice — DECLARES_METHOD → gui.server_events.modifiers._VehiclePrice._getParamName (Runtime class dictionary)
- gui.server_events.modifiers._VehiclePrice — DECLARES_METHOD → gui.server_events.modifiers._VehiclePrice._getParamPattern (Runtime class dictionary)
- gui.server_events.modifiers._VehiclePrice — DECLARES_METHOD → gui.server_events.modifiers._VehiclePrice._makeResultItem (Runtime class dictionary)
- gui.server_events.modifiers._VehiclePrice — DECLARES_METHOD → gui.server_events.modifiers._VehiclePrice.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers._VehiclePrice — INHERITS → gui.server_events.modifiers._ItemsPrice (Runtime class __bases__)
- gui.server_events.modifiers._VehicleRentPrice — DECLARES_METHOD → gui.server_events.modifiers._VehicleRentPrice._parse (Runtime class dictionary)
- gui.server_events.modifiers._VehicleRentPrice — DECLARES_METHOD → gui.server_events.modifiers._VehicleRentPrice.getValues (Runtime class dictionary)
- gui.server_events.modifiers._VehicleRentPrice — DECLARES_METHOD → gui.server_events.modifiers._VehicleRentPrice.packDiscounts (Runtime class dictionary)
- gui.server_events.modifiers._VehicleRentPrice — INHERITS → gui.server_events.modifiers._VehiclePrice (Runtime class __bases__)
- gui.server_events.modifiers.bwr — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.modifiers.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.server_events.modifiers — EXPOSES_RUNTIME_INSTANCE → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Instance found in module global namespace)
- gui.server_events.modifiers — IMPORTS → constants (Runtime module namespace reference)
- gui.server_events.modifiers — IMPORTS → gui.server_events.formatters (Runtime module namespace reference)
- gui.server_events.modifiers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.server_events.modifiers — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.server_events.modifiers — IMPORTS → nations (Runtime module namespace reference)
- gui.server_events.modifiers — IMPORTS → operator (Runtime module namespace reference)
- gui.server_events.modifiers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:18Z | runtime_introspection | Read-only REPL inventory: 277 symbols and 288 relationships.
