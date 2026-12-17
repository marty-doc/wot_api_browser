# gui.veh_post_progression.models.progression_step runtime API

- Module: gui.veh_post_progression.models.progression_step
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:40Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### gui.veh_post_progression.models.progression_step

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "Enum", 
    "ExtendedGuiItemEconomyCode", 
    "ExtendedMoney", 
    "PostProgressionStepItem", 
    "PostProgressionStepState", 
    "PurchaseCheckResult", 
    "PurchaseProvider", 
    "TreeStep", 
    "VALID_CHECK_RESULT", 
    "_STATE_TO_RESTRICTION", 
    "getActionModel", 
    "getPostProgressionPrice", 
    "typing", 
    "unique"
  ]
}

### gui.veh_post_progression.models.progression_step.Enum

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

### gui.veh_post_progression.models.progression_step.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.Enum", 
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

### gui.veh_post_progression.models.progression_step.ExtendedGuiItemEconomyCode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPOUND_PRICE", 
    "MOD_PERSISTENT", 
    "MULTI_NOT_EMPTY", 
    "MULTI_NOT_EXISTS", 
    "MULTI_NOT_PURCHASED", 
    "NOT_ENOUGH_CURRENCIES", 
    "NOT_ENOUGH_FREE_XP", 
    "NOT_ENOUGH_VEH_XP", 
    "NOT_ENOUGH_XP", 
    "STEP_LOCKED", 
    "STEP_RECIEVED", 
    "STEP_RESTRICTED", 
    "XP_COMPOUND_PRICE"
  ], 
  "bases": [
    "gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE"
  ]
}

### gui.veh_post_progression.models.progression_step.ExtendedMoney

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

### gui.veh_post_progression.models.progression_step.ExtendedMoney.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression_step.ExtendedMoney"
}

### gui.veh_post_progression.models.progression_step.ExtendedMoney.isXPCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.ExtendedMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/ext_money.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.ExtendedMoney.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.ExtendedMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/ext_money.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.ExtendedMoney.vehXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression_step.ExtendedMoney"
}

### gui.veh_post_progression.models.progression_step.ExtendedMoney.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression_step.ExtendedMoney"
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_PostProgressionStepItem__action", 
    "_PostProgressionStepItem__descriptor", 
    "_PostProgressionStepItem__getState", 
    "_PostProgressionStepItem__getStateCheckResult", 
    "_PostProgressionStepItem__isRestricted", 
    "_PostProgressionStepItem__price", 
    "_PostProgressionStepItem__state", 
    "action", 
    "getDirections", 
    "getLevel", 
    "getNextStepIDs", 
    "getParentStepID", 
    "getParentStepIDs", 
    "getPosition", 
    "getPrice", 
    "getRestrictions", 
    "getState", 
    "getType", 
    "getUnlockStrategy", 
    "isLocked", 
    "isReceived", 
    "isRestricted", 
    "isUnlocked", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "stepID"
  ], 
  "bases": [
    "gui.veh_post_progression.models.purchase.PurchaseProvider"
  ]
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem._PostProgressionStepItem__getState

- Kind: method
- Signature: (self, progressionState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressionState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem._PostProgressionStepItem__getStateCheckResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.action

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getDirections

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getNextStepIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getParentStepID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getParentStepIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getUnlockStrategy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isRestricted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.mayPurchase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "balance", 
      "ignoreState"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.mayPurchaseWithExchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "balance", 
      "creditsRate", 
      "ignoreState"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepItem.stepID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression_step.PostProgressionStepItem"
}

### gui.veh_post_progression.models.progression_step.PostProgressionStepState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "LOCKED", 
    "RECEIVED", 
    "RESTRICTED", 
    "UNLOCKED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.veh_post_progression.models.progression_step.PurchaseCheckResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.veh_post_progression.models.purchase.PurchaseCheckResult"
  ]
}

### gui.veh_post_progression.models.progression_step.PurchaseProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EXCHANGE_PROCESSORS", 
    "_PurchaseProvider__wallet", 
    "isEnoughMoney", 
    "mayConsume", 
    "mayConsumeWithExhange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.models.progression_step.PurchaseProvider.isEnoughMoney

- Kind: method
- Signature: (cls, balance, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PurchaseProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "balance", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/purchase.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PurchaseProvider.mayConsume

- Kind: method
- Signature: (cls, balance, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PurchaseProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "balance", 
      "price"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/purchase.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.PurchaseProvider.mayConsumeWithExhange

- Kind: method
- Signature: (cls, balance, price, creditsRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.PurchaseProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "balance", 
      "price", 
      "creditsRate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/purchase.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.TreeStep

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_readAction", 
    "action", 
    "addRequiredUnlock", 
    "directions", 
    "level", 
    "position", 
    "priceTag", 
    "readFromXML", 
    "requiredUnlocks", 
    "type", 
    "unlockStrategy", 
    "unlocks", 
    "vehicleFilter"
  ], 
  "bases": [
    "items.components.post_progression_components.SimpleItem"
  ]
}

### gui.veh_post_progression.models.progression_step.TreeStep._readAction

- Kind: method
- Signature: (xmlCtx, section, actionResolvers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.TreeStep", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "actionResolvers"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.TreeStep.addRequiredUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.TreeStep", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.TreeStep.readFromXML

- Kind: method
- Signature: (self, xmlCtx, section, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression_step.TreeStep", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/components/post_progression_components.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.VALID_CHECK_RESULT

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.veh_post_progression.models.purchase.PurchaseCheckResult"
}

### gui.veh_post_progression.models.progression_step.getActionModel

- Kind: function
- Signature: (parentStepID, stepActionInfo, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "parentStepID", 
      "stepActionInfo", 
      "progression"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/modifications.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.getPostProgressionPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "priceTag", 
      "vehType", 
      "priceContainer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/post_progression_prices_common.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression_step.unique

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

- gui.veh_post_progression.models.progression_step.Enum — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.Enum._convert (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step.ExtendedGuiItemEconomyCode — INHERITS → gui.shared.gui_items.GUI_ITEM_ECONOMY_CODE (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step.ExtendedMoney — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.ExtendedMoney — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.models.progression_step.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.veh_post_progression.models.progression_step.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.models.progression_step.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.veh_post_progression.models.progression_step.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.models.progression_step.ExtendedMoney.xp (Runtime property descriptor)
- gui.veh_post_progression.models.progression_step.ExtendedMoney — INHERITS → gui.shared.money.Money (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem._PostProgressionStepItem__getState (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem._PostProgressionStepItem__getStateCheckResult (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getDirections (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getLevel (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getNextStepIDs (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getParentStepID (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getParentStepIDs (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getPosition (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getPrice (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getRestrictions (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getState (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getType (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.getUnlockStrategy (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isLocked (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isReceived (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isRestricted (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.isUnlocked (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.mayPurchase (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_PROPERTY → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.action (Runtime property descriptor)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — DECLARES_PROPERTY → gui.veh_post_progression.models.progression_step.PostProgressionStepItem.stepID (Runtime property descriptor)
- gui.veh_post_progression.models.progression_step.PostProgressionStepItem — INHERITS → gui.veh_post_progression.models.purchase.PurchaseProvider (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step.PostProgressionStepState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step.PurchaseCheckResult — INHERITS → gui.veh_post_progression.models.purchase.PurchaseCheckResult (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step.PurchaseProvider — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PurchaseProvider.isEnoughMoney (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PurchaseProvider — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PurchaseProvider.mayConsume (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PurchaseProvider — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.PurchaseProvider.mayConsumeWithExhange (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.PurchaseProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step.TreeStep — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.TreeStep._readAction (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.TreeStep — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.TreeStep.addRequiredUnlock (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.TreeStep — DECLARES_METHOD → gui.veh_post_progression.models.progression_step.TreeStep.readFromXML (Runtime class dictionary)
- gui.veh_post_progression.models.progression_step.TreeStep — INHERITS → items.components.post_progression_components.SimpleItem (Runtime class __bases__)
- gui.veh_post_progression.models.progression_step — EXPOSES_RUNTIME_INSTANCE → gui.veh_post_progression.models.purchase.PurchaseCheckResult (Instance found in module global namespace)
- gui.veh_post_progression.models.progression_step — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:40Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 43 relationships.
