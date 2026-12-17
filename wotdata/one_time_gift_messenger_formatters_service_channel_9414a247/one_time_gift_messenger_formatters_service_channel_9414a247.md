# one_time_gift.messenger.formatters.service_channel runtime API

- Module: one_time_gift.messenger.formatters.service_channel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:28Z
- Symbols: 72
- Resources: 0

## Runtime symbols

### one_time_gift.messenger.formatters.service_channel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "BADGES_BLOCK", 
    "BATTLE_BONUS_X5_TOKEN", 
    "CREW_BONUS_X3_TOKEN", 
    "Currency", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ITEM_TYPES", 
    "MessageData", 
    "OTG_MISSION_TOKEN_PREFIX", 
    "OneTimeGiftAdditionalRewardsReceiveFormatter", 
    "OneTimeGiftCollectorRewardsReceiveFormatter", 
    "OneTimeGiftVehiclesReceiveFormatter", 
    "OneTimeGiftWDRCompensationReceiveFormatter", 
    "R", 
    "ServiceChannelFormatter", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getAchievementFactory", 
    "getCustomizationItem", 
    "getStyle", 
    "text_styles", 
    "vehicles"
  ]
}

### one_time_gift.messenger.formatters.service_channel.BADGES_BLOCK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift.messenger.formatters.service_channel.BATTLE_BONUS_X5_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### one_time_gift.messenger.formatters.service_channel.CREW_BONUS_X3_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### one_time_gift.messenger.formatters.service_channel.Currency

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

### one_time_gift.messenger.formatters.service_channel.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.Currency", 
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

### one_time_gift.messenger.formatters.service_channel.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.Currency", 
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

### one_time_gift.messenger.formatters.service_channel.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.Currency", 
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

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache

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

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache", 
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

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache", 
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

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache", 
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

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache", 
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

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache", 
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

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache", 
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

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache", 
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

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache", 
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

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache", 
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

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache", 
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

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache", 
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

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache", 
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

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache", 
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

### one_time_gift.messenger.formatters.service_channel.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IGoodiesCache", 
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

### one_time_gift.messenger.formatters.service_channel.IItemsCache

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

### one_time_gift.messenger.formatters.service_channel.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IItemsCache"
}

### one_time_gift.messenger.formatters.service_channel.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IItemsCache", 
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

### one_time_gift.messenger.formatters.service_channel.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IItemsCache", 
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

### one_time_gift.messenger.formatters.service_channel.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IItemsCache"
}

### one_time_gift.messenger.formatters.service_channel.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IItemsCache", 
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

### one_time_gift.messenger.formatters.service_channel.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IItemsCache", 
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

### one_time_gift.messenger.formatters.service_channel.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.messenger.formatters.service_channel.IItemsCache"
}

### one_time_gift.messenger.formatters.service_channel.ITEM_TYPES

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

### one_time_gift.messenger.formatters.service_channel.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### one_time_gift.messenger.formatters.service_channel.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.MessageData", 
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

### one_time_gift.messenger.formatters.service_channel.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.MessageData", 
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

### one_time_gift.messenger.formatters.service_channel.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.MessageData", 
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

### one_time_gift.messenger.formatters.service_channel.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.messenger.formatters.service_channel.MessageData"
}

### one_time_gift.messenger.formatters.service_channel.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.messenger.formatters.service_channel.MessageData"
}

### one_time_gift.messenger.formatters.service_channel.OTG_MISSION_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__BREAK_LINE", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__BULLET", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__CURRENCY_ORDER", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__INDENT", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__OTG_MESSAGES", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatAchievements", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatBulletList", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCrewBook", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencies", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencyCount", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCustomization", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatGoodies", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatItems", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatLines", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatPremium", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatSlots", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatTokens", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatVehicles", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__goodiesCache", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__itemsCache", 
    "_TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatAchievements

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatBulletList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "lines", 
      "style"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCrewBook

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencies

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencyCount

- Kind: method
- Signature: (currencyName, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "currencyName", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCustomization

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatGoodies

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatItems

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatLines

- Kind: method
- Signature: (self, lines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lines"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatPremium

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "style"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatTokens

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatVehicles

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_OneTimeGiftCollectorRewardsReceiveFormatter__BREAK_LINE", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__INDENT", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__OTG_MESSAGES", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__TEMPLATE", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__formatAchievements", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__formatLines", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__goodiesCache", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__itemsCache", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatAchievements

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatLines

- Kind: method
- Signature: (self, lines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lines"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_OneTimeGiftVehiclesReceiveFormatter__BREAK_LINE", 
    "_OneTimeGiftVehiclesReceiveFormatter__BULLET", 
    "_OneTimeGiftVehiclesReceiveFormatter__INDENT", 
    "_OneTimeGiftVehiclesReceiveFormatter__SEPARATOR", 
    "_OneTimeGiftVehiclesReceiveFormatter__TEMPLATE", 
    "_OneTimeGiftVehiclesReceiveFormatter__formatVehicles", 
    "_OneTimeGiftVehiclesReceiveFormatter__itemsCache", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter._OneTimeGiftVehiclesReceiveFormatter__formatVehicles

- Kind: method
- Signature: (self, vehiclesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehiclesData"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.OneTimeGiftWDRCompensationReceiveFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_TEMPLATE"
  ], 
  "bases": [
    "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
  ]
}

### one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "data", 
      "key", 
      "priorityLevel", 
      "messageType", 
      "messageSubtype", 
      "decorator"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### one_time_gift.messenger.formatters.service_channel.getAchievementFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "record", 
      "dossier"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/factories.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.getCustomizationItem

- Kind: function
- Signature: (itemId, customizationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemId", 
      "customizationName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel_helpers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### one_time_gift.messenger.formatters.service_channel.getStyle

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "currency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/formatters/currency.py", 
    "first_line": 47, 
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

- one_time_gift.messenger.formatters.service_channel.Currency — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.Currency.convertExternal (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.Currency — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.Currency.currencyExternalName (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.Currency — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.Currency.currencyInternalName (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IGoodiesCache.clear (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IGoodiesCache.fini (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDemountKit (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDemountKits (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDiscount (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getDiscounts (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getGoodie (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IGoodiesCache.init (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.IItemsCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IItemsCache.fini (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IItemsCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IItemsCache.init (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IItemsCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IItemsCache.onDisconnected (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IItemsCache — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.IItemsCache.update (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.IItemsCache — DECLARES_PROPERTY → one_time_gift.messenger.formatters.service_channel.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- one_time_gift.messenger.formatters.service_channel.IItemsCache — DECLARES_PROPERTY → one_time_gift.messenger.formatters.service_channel.IItemsCache.items (Runtime property descriptor)
- one_time_gift.messenger.formatters.service_channel.IItemsCache — DECLARES_PROPERTY → one_time_gift.messenger.formatters.service_channel.IItemsCache.waitForSync (Runtime property descriptor)
- one_time_gift.messenger.formatters.service_channel.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.MessageData._asdict (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.MessageData._make (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.MessageData — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.MessageData._replace (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → one_time_gift.messenger.formatters.service_channel.MessageData.data (Runtime property descriptor)
- one_time_gift.messenger.formatters.service_channel.MessageData — DECLARES_PROPERTY → one_time_gift.messenger.formatters.service_channel.MessageData.settings (Runtime property descriptor)
- one_time_gift.messenger.formatters.service_channel.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatAchievements (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatBulletList (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCrewBook (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencies (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencyCount (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCustomization (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatGoodies (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatItems (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatLines (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatPremium (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatSlots (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatTokens (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatVehicles (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter.format (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatAchievements (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatLines (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter.format (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftCollectorRewardsReceiveFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter._OneTimeGiftVehiclesReceiveFormatter__formatVehicles (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter.format (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftVehiclesReceiveFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.OneTimeGiftWDRCompensationReceiveFormatter — INHERITS → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.format (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter — DECLARES_METHOD → one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- one_time_gift.messenger.formatters.service_channel.ServiceChannelFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.messenger.formatters.service_channel — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- one_time_gift.messenger.formatters.service_channel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- one_time_gift.messenger.formatters.service_channel — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- one_time_gift.messenger.formatters.service_channel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- one_time_gift.messenger.formatters.service_channel — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:28Z | runtime_introspection | Read-only REPL inventory: 72 symbols and 67 relationships.
