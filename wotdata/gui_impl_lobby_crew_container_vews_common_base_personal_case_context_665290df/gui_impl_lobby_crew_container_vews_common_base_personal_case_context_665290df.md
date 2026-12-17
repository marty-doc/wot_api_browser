# gui.impl.lobby.crew.container_vews.common.base_personal_case_context runtime API

- Module: gui.impl.lobby.crew.container_vews.common.base_personal_case_context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:35Z
- Symbols: 75
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BasePersonalCaseContext", 
    "Currency", 
    "ISpecialSoundCtrl", 
    "ItemPrice", 
    "Money", 
    "TankmanContext", 
    "dependency", 
    "getSpecialVoiceTag", 
    "typing"
  ]
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getRetrainPrice", 
    "_getUniqueVoiceoverParams", 
    "_retrainPrice", 
    "_specialSounds", 
    "_voiceoverParams", 
    "retrainPrice", 
    "tankmanCurrentVehicle", 
    "tankmanNativeVehicle", 
    "update", 
    "voiceoverParams"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.TankmanContext"
  ]
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext._getRetrainPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/base_personal_case_context.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext._getUniqueVoiceoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/base_personal_case_context.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.retrainPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.tankmanCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.tankmanNativeVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.update

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/container_vews/common/base_personal_case_context.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.voiceoverParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency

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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.arenaMusicSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.checkTagForSpecialVoice

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.setPlayerVehicle

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclePublicInfo", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.specialVoice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice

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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.defPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getActionPrc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getActionPrcAsMoney

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.isActionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.price

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money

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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money", 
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

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_tankman", 
    "_tankmanCurrentVehicle", 
    "_tankmanID", 
    "_tankmanNativeVehicle", 
    "tankman", 
    "tankmanID", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.context.ContextBase"
  ]
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.tankmanID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext"
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.update

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/container_views/base/context.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.container_vews.common.base_personal_case_context.getSpecialVoiceTag

- Kind: function
- Signature: (tankman, specialSoundCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tankman", 
      "specialSoundCtrl"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2099, 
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

- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext._getRetrainPrice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext._getUniqueVoiceoverParams (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.retrainPrice (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.tankmanCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.tankmanNativeVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext.voiceoverParams (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.BasePersonalCaseContext — INHERITS → gui.impl.lobby.container_views.base.context.TankmanContext (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ISpecialSoundCtrl — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.getCurrency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.isActionPrice (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.isDefined (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.defPrice (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice.price (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.ItemPrice — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._copy (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.apply (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.copy (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.get (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.items (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.replace (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.credits (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money.gold (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext — DECLARES_METHOD → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.update (Runtime class dictionary)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext — DECLARES_PROPERTY → gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext.tankmanID (Runtime property descriptor)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context.TankmanContext — INHERITS → gui.impl.lobby.container_views.base.context.ContextBase (Runtime class __bases__)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.container_vews.common.base_personal_case_context — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:35Z | runtime_introspection | Read-only REPL inventory: 75 symbols and 75 relationships.
