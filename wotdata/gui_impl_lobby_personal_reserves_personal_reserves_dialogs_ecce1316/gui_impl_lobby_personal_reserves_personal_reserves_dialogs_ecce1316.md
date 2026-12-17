# gui.impl.lobby.personal_reserves.personal_reserves_dialogs runtime API

- Module: gui.impl.lobby.personal_reserves.personal_reserves_dialogs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:45Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "BOOSTER_IMAGE_LOOKUP", 
    "Booster", 
    "ButtonType", 
    "BuyAndActivateBoosterDialogBuilder", 
    "BuyGoldDialogBuilder", 
    "CancelButton", 
    "ConfirmButton", 
    "CurrencySize", 
    "DefaultDialogPlaceHolders", 
    "DialogButtons", 
    "FullScreenDialogWindowWrapper", 
    "GOODIE_RESOURCE_TYPE", 
    "IconPositionLogicEnum", 
    "ImageSubstitution", 
    "R", 
    "ResDialogBuilder", 
    "SimpleTextContent", 
    "SinglePriceFooter", 
    "TYPE_CHECKING", 
    "UPGRADE_IMAGE_LOOKUP", 
    "adisp_async", 
    "backport", 
    "getBuyAndActivateBoosterDialog", 
    "getBuyGoldDialog", 
    "getUpgradeBoosterDialog", 
    "showDialogAndLogInteraction", 
    "wg_async"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_Booster__buildPrice", 
    "_Booster__epicController", 
    "_Booster__getActiveBoosterTypes", 
    "_Booster__getActiveBoostersByCategory", 
    "_Booster__getActiveResources", 
    "_Booster__readyForEvent", 
    "_isEnoughMoney", 
    "buyPrices", 
    "category", 
    "getBonusDescription", 
    "getBuyPrice", 
    "getDescription", 
    "getExpiryDate", 
    "getExpiryDateStr", 
    "getIsAttainable", 
    "getQualityIcon", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortLeftTimeStr", 
    "getTypeAsString", 
    "inCooldown", 
    "isAvailable", 
    "isEventBooster", 
    "isHidden", 
    "isReadyToActivate", 
    "isReadyToUpdate", 
    "isReadyToUse", 
    "kpi", 
    "longDescriptionSpecial", 
    "mayPurchase", 
    "quality", 
    "sellPrices", 
    "shortDescriptionSpecial"
  ], 
  "bases": [
    "gui.goodies.goodie_items.BoosterUICommon"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__buildPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__getActiveBoosterTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__getActiveBoostersByCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__getActiveResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__readyForEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._isEnoughMoney

- Kind: method
- Signature: (cls, prices, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "prices", 
      "money"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.category

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getBonusDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valueFormatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preferred"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "valueFormatter"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getExpiryDate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getExpiryDateStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getIsAttainable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getQualityIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "preferred"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getShortLeftTimeStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getTypeAsString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.inCooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isEventBooster

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isReadyToActivate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isReadyToUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isReadyToUse

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/goodies/goodie_items.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.quality

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ButtonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "GHOST", 
    "MAIN", 
    "PRIMARY", 
    "PRIMARY_GREEN", 
    "PRIMARY_RED", 
    "SECONDARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_extendTemplate", 
    "_getConfirmLabel", 
    "boosterPrice", 
    "needsToBuy", 
    "setWarning", 
    "warning"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ResDialogBuilder"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder._extendTemplate

- Kind: method
- Signature: (self, template)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "template"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_dialogs.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder._getConfirmLabel

- Kind: method
- Signature: (self, needsToBuy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "needsToBuy"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_dialogs.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder.setWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_dialogs.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_extendTemplate", 
    "boosterPrice", 
    "setWarning", 
    "warning"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ResDialogBuilder"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder._extendTemplate

- Kind: method
- Signature: (self, template)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "template"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_dialogs.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder.setWarning

- Kind: method
- Signature: (self, warning)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "warning"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_dialogs.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.CancelButton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ConfirmButton

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.CurrencySize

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

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DefaultDialogPlaceHolders

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CONTENT", 
    "FOOTER", 
    "ICON", 
    "TITLE", 
    "TOP_RIGHT", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DefaultDialogPlaceHolders._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DefaultDialogPlaceHolders", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/dialogs/default_dialog_place_holders.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DialogButtons

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_FullScreenDialogWindowWrapper__NOTIFICATIONS_LOCK_KEY", 
    "_FullScreenDialogWindowWrapper__gui", 
    "_FullScreenDialogWindowWrapper__makeNotificationLockKey", 
    "_blur", 
    "_doBlur", 
    "_finalize", 
    "_initialize", 
    "_wrappedView", 
    "createIfNotExist", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper.createIfNotExist

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "layoutID", 
      "wrappedViewClass", 
      "parent"
    ], 
    "code_flags": 79, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper.stopWaiting

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper.wait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dialogs/full_screen_dialog_view.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.GOODIE_RESOURCE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREDITS", 
    "CREW_XP", 
    "FL_XP", 
    "FREE_XP", 
    "FREE_XP_CREW_XP", 
    "FREE_XP_MAIN_XP", 
    "GOLD", 
    "XP"
  ], 
  "bases": []
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.IconPositionLogicEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BOTTOMALIGNMENT", 
    "CENTREDANDTHROUGHCONTENT", 
    "MOVECONTENTBELOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ImageSubstitution(resourceID, placeholder, marginTop, marginRight, marginBottom, marginLeft)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "marginBottom", 
    "marginLeft", 
    "marginRight", 
    "marginTop", 
    "placeholder", 
    "resourceID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution", 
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

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ImageSubstitution object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution", 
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

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ImageSubstitution object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution", 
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

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginBottom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginRight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginTop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.placeholder

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.resourceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ResDialogBuilder__showBalance", 
    "_extendTemplate", 
    "setMessagesAndButtons", 
    "setShowBalance"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder._extendTemplate

- Kind: method
- Signature: (self, template)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "template"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder.setMessagesAndButtons

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "message", 
      "buttons", 
      "focusedButtonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:_wulf.ResAccessor>", 
      "submit"
    ], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder.setShowBalance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/dialogs/gf_builders.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SimpleTextContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.common.simple_text.SimpleText"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SinglePriceFooter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.common.single_price.SinglePrice"
  ]
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.getBuyAndActivateBoosterDialog

- Kind: function
- Signature: (booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "booster"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_dialogs.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.getBuyGoldDialog

- Kind: function
- Signature: (booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "booster"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_dialogs.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.getUpgradeBoosterDialog

- Kind: function
- Signature: (booster, previousBooster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "booster", 
      "previousBooster"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_dialogs.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.showDialogAndLogInteraction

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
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

- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__buildPrice (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__getActiveBoosterTypes (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__getActiveBoostersByCategory (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__getActiveResources (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__readyForEvent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._isEnoughMoney (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getBonusDescription (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getBuyPrice (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getDescription (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getExpiryDate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getExpiryDateStr (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getIsAttainable (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getQualityIcon (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getSellPrice (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getShortLeftTimeStr (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getTypeAsString (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.buyPrices (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.category (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.inCooldown (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isAvailable (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isEventBooster (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isHidden (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isReadyToActivate (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isReadyToUpdate (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isReadyToUse (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.kpi (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.quality (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.sellPrices (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster — INHERITS → gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ButtonType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder._getConfirmLabel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder.setWarning (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder — INHERITS → gui.impl.dialogs.gf_builders.ResDialogBuilder (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder.setWarning (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder — INHERITS → gui.impl.dialogs.gf_builders.ResDialogBuilder (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.CancelButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ConfirmButton — INHERITS → gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.CurrencySize — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DefaultDialogPlaceHolders — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DefaultDialogPlaceHolders._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DefaultDialogPlaceHolders — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DialogButtons — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper._finalize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper.createIfNotExist (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper.stopWaiting (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper.wait (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper — INHERITS → gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.IconPositionLogicEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution._asdict (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution._make (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution._replace (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginBottom (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginLeft (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginRight (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginTop (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.placeholder (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution — DECLARES_PROPERTY → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.resourceID (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder — DECLARES_METHOD → gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder.setShowBalance (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder — INHERITS → gui.impl.dialogs.gf_builders.BaseDialogBuilder (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SimpleTextContent — INHERITS → gui.impl.dialogs.sub_views.common.simple_text.SimpleText (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SinglePriceFooter — INHERITS → gui.impl.dialogs.sub_views.common.single_price.SinglePrice (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:45Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 72 relationships.
