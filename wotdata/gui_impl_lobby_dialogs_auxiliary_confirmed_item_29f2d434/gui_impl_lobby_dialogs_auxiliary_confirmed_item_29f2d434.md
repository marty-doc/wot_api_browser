# gui.impl.lobby.dialogs.auxiliary.confirmed_item runtime API

- Module: gui.impl.lobby.dialogs.auxiliary.confirmed_item
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:24Z
- Symbols: 145
- Resources: 0

## Runtime symbols

### gui.impl.lobby.dialogs.auxiliary.confirmed_item

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ACTION_TYPES", 
    "BuyPriceModelBuilder", 
    "CTX_VEHICLE_INV_ID", 
    "ConfirmedArtefact", 
    "ConfirmedBattleAbility", 
    "ConfirmedBattleBooster", 
    "ConfirmedDualGun", 
    "ConfirmedItem", 
    "ConfirmedItemModel", 
    "ConfirmedItemWarningTypes", 
    "ConfirmedModule", 
    "ConfirmedOptDevice", 
    "ConfirmedPostProgressionActionItem", 
    "ConfirmedPostProgressionPairModification", 
    "ConfirmedShell", 
    "DependsOnDevicesWarning", 
    "FITTING_TYPES", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ITEM_PRICE_EMPTY", 
    "IWotPlusController", 
    "ItemHighlightTypes", 
    "PairModificationsWillBeDemount", 
    "R", 
    "REQ_CRITERIA", 
    "SUPPORTED_TYPES", 
    "backport", 
    "dependency", 
    "getHighlightsTypeByItem", 
    "getOverlayTypeByItem", 
    "typing"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ACTION_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BIT_PACK", 
    "FEATURE", 
    "MODIFICATION", 
    "PAIR_MODIFICATION"
  ], 
  "bases": []
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_itemsCache", 
    "fillPriceItemModel", 
    "fillPriceModel"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.PriceModelBuilder"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder._createPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "value", 
      "balance", 
      "checkBalanceAvailability"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder.fillPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "array", 
      "price", 
      "balance", 
      "checkBalanceAvailability"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder.fillPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "cls", 
      "priceModel", 
      "price", 
      "action", 
      "defPrice", 
      "checkBalanceAvailability", 
      "priceID", 
      "balance"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/wrappers/user_compound_price_model.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.CTX_VEHICLE_INV_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createFromGUIItem", 
    "getHighlightsType", 
    "getImageSource", 
    "getOverlayType"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.getHighlightsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.getImageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "createFromGUIItem", 
    "getHighlightsType", 
    "getImageSource", 
    "getLevel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.getHighlightsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.getImageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ConfirmedBattleBooster__getBoosterReplaceCriteria", 
    "_ConfirmedBattleBooster__itemsCache", 
    "_setWarnings", 
    "createFromGUIItem", 
    "getOverlayType"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster._ConfirmedBattleBooster__getBoosterReplaceCriteria

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehInvID"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster._setWarnings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "createFromGUIItem", 
    "getImageSource"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun.getImageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ctx", 
    "_item", 
    "_setWarnings", 
    "_warnings", 
    "canUseDemountKit", 
    "createFromGUIItem", 
    "getCofirmedItemViewModel", 
    "getHighlightsType", 
    "getImageSource", 
    "getLevel", 
    "getName", 
    "getOptItemDescKey", 
    "getOverlayType", 
    "getRemovalPrice", 
    "getTypeID", 
    "getWarnings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem._setWarnings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.canUseDemountKit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getCofirmedItemViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getHighlightsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getImageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getOptItemDescKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getRemovalPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getWarnings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "demountPrice", 
    "getDemountPriceType", 
    "getHighlightType", 
    "getImageSource", 
    "getLevel", 
    "getName", 
    "getOptItemDescKey", 
    "getOverlayType", 
    "setHighlightType", 
    "setImageSource", 
    "setLevel", 
    "setName", 
    "setOptItemDescKey", 
    "setOverlayType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/confirmed_item_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.demountPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getDemountPriceType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/confirmed_item_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getHighlightType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/confirmed_item_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getImageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/confirmed_item_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/confirmed_item_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/confirmed_item_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getOptItemDescKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/confirmed_item_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/confirmed_item_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setHighlightType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/confirmed_item_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setImageSource

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/confirmed_item_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/confirmed_item_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/confirmed_item_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setOptItemDescKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/confirmed_item_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/confirmed_item_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemWarningTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DEPENDS_ON_DEVICES", 
    "PAIR_MODIFICATIONS_WILL_BE_DEMOUNT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "createFromGUIItem", 
    "getImageSource"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule.getImageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_ConfirmedOptDevice__itemsCache", 
    "_ConfirmedOptDevice__wotPlus", 
    "canUseDemountKit", 
    "createFromGUIItem", 
    "getOptItemDescKey", 
    "getRemovalPrice"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.canUseDemountKit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.getOptItemDescKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.getRemovalPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ConfirmedPostProgressionActionItem__itemsCache", 
    "createFromGUIItem", 
    "getImageSource", 
    "getLevel", 
    "getName"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.getImageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ConfirmedPostProgressionPairModification__itemsCache", 
    "_setWarnings", 
    "createFromGUIItem", 
    "getHighlightsType", 
    "getImageSource"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification._setWarnings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification.getHighlightsType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification.getImageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "createFromGUIItem", 
    "getImageSource"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell.createFromGUIItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "item", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell.getImageSource

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_DependsOnDevicesWarning__devicesName", 
    "getDevicesName", 
    "getType"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning.getDevicesName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item_helpers.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item_helpers.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.FITTING_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "ARTEFACT_SLOTS", 
    "BATTLE_ABILITY", 
    "BOOSTER", 
    "CHASSIS_FITTING_ITEM_RENDERER", 
    "CREW_BOOKS", 
    "CUSTOMIZATION", 
    "ENGINE_FITTING_BIG_ITEM_RENDERER", 
    "ENGINE_FITTING_ITEM_RENDERER", 
    "EQUIPMENT", 
    "FITTING_RENDERERS", 
    "GUN_TURRET_FITTING_ITEM_RENDERER", 
    "HANGAR_POPOVER_TOP_MARGIN", 
    "ITEM_TARGETS", 
    "LARGE_POPOVER_WIDTH", 
    "MANDATORY_SLOTS", 
    "MANDATORY_SLOTS_OVERRIDES", 
    "MEDUIM_POPOVER_WIDTH", 
    "MODULE", 
    "MODULE_FITTING_RENDERER_DATA_CLASS_NAME", 
    "OPTIONAL_DEVICE", 
    "ORDER", 
    "RADIO_FITTING_ITEM_RENDERER", 
    "RESERVES_SLOTS", 
    "RESERVE_FITTING_ITEM_RENDERER", 
    "RESERVE_PARAMS_ITEM_RENDERER", 
    "RESERVE_POPOVER_WIDTH", 
    "RESERVE_SLOT1", 
    "RESERVE_SLOT2", 
    "RESERVE_SLOT3", 
    "SHELL", 
    "SHORT_POPOVER_WIDTH", 
    "STORE_SLOTS", 
    "TARGET_HANGAR", 
    "TARGET_HANGAR_CANT_INSTALL", 
    "TARGET_HANGAR_DUPLICATE", 
    "TARGET_OTHER", 
    "TARGET_VEHICLE", 
    "VEHICLE", 
    "VEHICLE_CHASSIS", 
    "VEHICLE_CHASSIS_OVERRIDE", 
    "VEHICLE_DUAL_GUN", 
    "VEHICLE_ENGINE", 
    "VEHICLE_GUN", 
    "VEHICLE_GUN_OVERRIDE", 
    "VEHICLE_RADIO", 
    "VEHICLE_TURRET", 
    "VEHICLE_WHEELED_CHASSIS", 
    "VEHPREVIEW_POPOVER_MIN_AVAILABLE_HEIGHT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.GUI_ITEM_TYPE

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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache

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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache"
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ItemHighlightTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_REPLACE", 
    "BUILT_IN_EQUIPMENT", 
    "EMPTY", 
    "EQUIPMENT_PLUS", 
    "INCOMPATIBLE_EQUIPMENT", 
    "MODERNIZED", 
    "MODERNIZED1", 
    "MODERNIZED2", 
    "MODERNIZED3", 
    "OPTIONAL_DEVICE", 
    "POST_PROGRESSION_MODIFICATION", 
    "PROGRESSION_STYLE_UPGRADED", 
    "TROPHY", 
    "TROPHY_BASIC", 
    "TROPHY_UPGRADED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.ItemHighlightTypes._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.ItemHighlightTypes", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/constants/item_highlight_types.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.PairModificationsWillBeDemount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning"
  ]
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.PairModificationsWillBeDemount.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.PairModificationsWillBeDemount", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item_helpers.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA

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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA", 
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

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.getHighlightsTypeByItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "typeToCriteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item_helpers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.dialogs.auxiliary.confirmed_item.getOverlayTypeByItem

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "typeToCriteria"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/auxiliary/confirmed_item_helpers.py", 
    "first_line": 80, 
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

- gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.BuyPriceModelBuilder — INHERITS → gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.getHighlightsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.getHighlightsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility.getLevel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleAbility — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster._ConfirmedBattleBooster__getBoosterReplaceCriteria (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster._setWarnings (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedBattleBooster — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedDualGun — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getDemountPriceType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getHighlightType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getName (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getOptItemDescKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setHighlightType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setName (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setOptItemDescKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.setOverlayType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — DECLARES_PROPERTY → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel.demountPrice (Runtime property descriptor)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItemWarningTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem._setWarnings (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.canUseDemountKit (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getCofirmedItemViewModel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getHighlightsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getLevel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getName (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getOptItemDescKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getOverlayType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getRemovalPrice (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getTypeID (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem.getWarnings (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedModule — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.canUseDemountKit (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.getOptItemDescKey (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice.getRemovalPrice (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedOptDevice — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedArtefact (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.getLevel (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem.getName (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification._setWarnings (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification.getHighlightsType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionPairModification — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedPostProgressionActionItem (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell.createFromGUIItem (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell.getImageSource (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedShell — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ConfirmedItem (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning.getDevicesName (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.DependsOnDevicesWarning — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.FITTING_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ItemHighlightTypes — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.ItemHighlightTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.ItemHighlightTypes — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.PairModificationsWillBeDemount — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.PairModificationsWillBeDemount.getType (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.PairModificationsWillBeDemount — INHERITS → gui.impl.lobby.dialogs.auxiliary.confirmed_item_helpers.BaseConfirmedItemWarning (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.dialogs.auxiliary.confirmed_item — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:24Z | runtime_introspection | Read-only REPL inventory: 145 symbols and 143 relationships.
