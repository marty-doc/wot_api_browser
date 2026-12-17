# gui.impl.lobby.awards.packers runtime API

- Module: gui.impl.lobby.awards.packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:19Z
- Symbols: 166
- Resources: 0

## Runtime symbols

### gui.impl.lobby.awards.packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "AsyncBonusUIPacker", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BaseBonusUIPacker", 
    "BonusUIPacker", 
    "Customization3Dand2DbonusUIPacker", 
    "CustomizationBonusUIPacker", 
    "IItemsCache", 
    "IOffersDataProvider", 
    "IPurchaseCache", 
    "MultiAwardVehiclesBonusUIPacker", 
    "OFFER_TOKEN_PREFIX", 
    "R", 
    "RentType", 
    "RentTypeEnum", 
    "RewardModel", 
    "SupportedTokenTypes", 
    "TOOLTIPS_CONSTANTS", 
    "TokenDataPrefetcher", 
    "TooltipData", 
    "VEH_COMP_R_ID", 
    "VEH_FOR_CHOOSE_ID", 
    "VehiclesBonusUIPacker", 
    "_AdditionalCustomizationBonusUIPacker", 
    "_GAMEPLAY_TO_UI_RENT_MAPPING", 
    "_LOCAL_FOLDER_NAME", 
    "_MultiProductAwardTokenBonusUIPacker", 
    "_TmanTemplateProductBonusPacker", 
    "_convertRentType", 
    "_getOffersTokenStateData", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "createTooltipData", 
    "dependency", 
    "getAdditionalAwardsBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getIconResourceName", 
    "getMultipleProductAwardsBonusPacker", 
    "getNationLessName", 
    "getRecruitInfo", 
    "getVehicleUIData", 
    "int2roman", 
    "logging", 
    "makeTooltip", 
    "tankmen", 
    "typing"
  ]
}

### gui.impl.lobby.awards.packers.AsyncBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "requestData", 
    "requestToolTip"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BonusUIPacker"
  ]
}

### gui.impl.lobby.awards.packers.AsyncBonusUIPacker.requestData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.AsyncBonusUIPacker", 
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

### gui.impl.lobby.awards.packers.AsyncBonusUIPacker.requestToolTip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.AsyncBonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BACKPORT_TOOLTIP_CONTENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.awards.packers.BaseBonusUIPacker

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

### gui.impl.lobby.awards.packers.BaseBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BaseBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BaseBonusUIPacker._isCollectionItem

- Kind: method
- Signature: (cls, collectionItemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BaseBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BaseBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BaseBonusUIPacker.asyncGetToolTip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BaseBonusUIPacker.asyncPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BaseBonusUIPacker.getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BaseBonusUIPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BaseBonusUIPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BaseBonusUIPacker.pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BaseBonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BonusUIPacker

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

### gui.impl.lobby.awards.packers.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BonusUIPacker", 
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

### gui.impl.lobby.awards.packers.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.BonusUIPacker", 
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

### gui.impl.lobby.awards.packers.Customization3Dand2DbonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_3D_STYLE_ICON_NAME", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### gui.impl.lobby.awards.packers.Customization3Dand2DbonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.Customization3Dand2DbonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.CustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_getToolTipData", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getToolTipData

- Kind: method
- Signature: (cls, itemCustomization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemCustomization"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IItemsCache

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

### gui.impl.lobby.awards.packers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.IItemsCache"
}

### gui.impl.lobby.awards.packers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IItemsCache", 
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

### gui.impl.lobby.awards.packers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IItemsCache", 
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

### gui.impl.lobby.awards.packers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.IItemsCache"
}

### gui.impl.lobby.awards.packers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IItemsCache", 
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

### gui.impl.lobby.awards.packers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IItemsCache", 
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

### gui.impl.lobby.awards.packers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.IItemsCache"
}

### gui.impl.lobby.awards.packers.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider"
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IPurchaseCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "canBeRequestedFromProduct", 
    "fini", 
    "getCachedPurchase", 
    "getProductCode", 
    "init", 
    "requestPurchaseByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.awards.packers.IPurchaseCache.canBeRequestedFromProduct

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IPurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/catalog_service_controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IPurchaseCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IPurchaseCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/catalog_service_controller.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IPurchaseCache.getCachedPurchase

- Kind: method
- Signature: (self, pId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IPurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/catalog_service_controller.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IPurchaseCache.getProductCode

- Kind: method
- Signature: (self, pId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IPurchaseCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/catalog_service_controller.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IPurchaseCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IPurchaseCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/platform/catalog_service_controller.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.IPurchaseCache.requestPurchaseByID

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.IPurchaseCache", 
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

### gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_MultiAwardVehiclesBonusUIPacker__convertCompensationTooltip", 
    "_SPECIAL_ALIAS", 
    "_getContentId", 
    "_getVehicleCompensationTooltipContent", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packVehicleBonusModel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

### gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._MultiAwardVehiclesBonusUIPacker__convertCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle, tooltipData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonusComp", 
      "vehicle", 
      "tooltipData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._getVehicleCompensationTooltipContent

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._packCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusComp", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicle", 
      "vehInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vInfo", 
      "isRent", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.OFFER_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.awards.packers.RentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLES_RENT", 
    "NO_RENT", 
    "SEASON_CYCLE_RENT", 
    "SEASON_RENT", 
    "TELECOM_RENT", 
    "TIME_RENT", 
    "WINS_RENT", 
    "WOTPLUS_RENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.awards.packers.RentTypeEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLES", 
    "DAYS", 
    "NONE", 
    "WINS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.awards.packers.RewardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getIconBig", 
    "getIconSmall", 
    "getIsFromStorage", 
    "getIsVehicleOnChoice", 
    "getItem", 
    "getItemID", 
    "getUserName", 
    "getVehicleLevel", 
    "getVehicleRentType", 
    "getVehicleRentValue", 
    "getVehicleType", 
    "setIcon", 
    "setIconBig", 
    "setIconSmall", 
    "setIsFromStorage", 
    "setIsVehicleOnChoice", 
    "setItem", 
    "setItemID", 
    "setUserName", 
    "setVehicleLevel", 
    "setVehicleRentType", 
    "setVehicleRentValue", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel"
  ]
}

### gui.impl.lobby.awards.packers.RewardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.getIconBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.getIconSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.getIsFromStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.getIsVehicleOnChoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.getItemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.getVehicleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.getVehicleRentType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.getVehicleRentValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.setIconBig

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.setIconSmall

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.setIsFromStorage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.setIsVehicleOnChoice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.setItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.setItemID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.setVehicleLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.setVehicleRentType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.setVehicleRentValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.RewardModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.SupportedTokenTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BATTLE_TOKEN", 
    "PROGRESSION_XP_TOKEN", 
    "TOKENS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.awards.packers.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.awards.packers.TokenDataPrefetcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_TokenDataPrefetcher__purchaseCache", 
    "getImageData", 
    "prefetch"
  ], 
  "bases": [
    "gui.impl.lobby.awards.prefetch._IPrefetcher"
  ]
}

### gui.impl.lobby.awards.packers.TokenDataPrefetcher.getImageData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.TokenDataPrefetcher", 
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

### gui.impl.lobby.awards.packers.TokenDataPrefetcher.prefetch

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.TokenDataPrefetcher", 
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

### gui.impl.lobby.awards.packers.TooltipData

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

### gui.impl.lobby.awards.packers.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData", 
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

### gui.impl.lobby.awards.packers.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData", 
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

### gui.impl.lobby.awards.packers.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData", 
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

### gui.impl.lobby.awards.packers.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData"
}

### gui.impl.lobby.awards.packers.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData"
}

### gui.impl.lobby.awards.packers.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData"
}

### gui.impl.lobby.awards.packers.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData"
}

### gui.impl.lobby.awards.packers.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.awards.packers.TooltipData"
}

### gui.impl.lobby.awards.packers.VEH_COMP_R_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.awards.packers.VEH_FOR_CHOOSE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_SPECIAL_ALIAS", 
    "_createUIName", 
    "_getCompensation", 
    "_getContentId", 
    "_getLabel", 
    "_getRentExpiryTime", 
    "_getToolTip", 
    "_pack", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packTooltips", 
    "_packVehicle", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._createUIName

- Kind: method
- Signature: (cls, bonus, isRent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "isRent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getCompensation

- Kind: method
- Signature: (cls, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getRentExpiryTime

- Kind: method
- Signature: (rentDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rentDays"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonusComp", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicle", 
      "vehInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltips

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicle

- Kind: method
- Signature: (cls, bonus, vehInfo, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehInfo", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehInfo", 
      "isRent", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicles

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers.VehiclesBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "label"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers._LOCAL_FOLDER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_MultiProductAwardTokenBonusUIPacker__itemsCache", 
    "_MultiProductAwardTokenBonusUIPacker__offersProvider", 
    "_MultiProductAwardTokenBonusUIPacker__purchaseCache", 
    "_getContentId", 
    "asyncGetToolTip", 
    "asyncPack", 
    "isAsync"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker.asyncGetToolTip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker", 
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

### gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker.asyncPack

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker", 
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

### gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_TmanTemplateProductBonusPacker__getBonusImageName", 
    "_TmanTemplateProductBonusPacker__isBigImageUsed", 
    "_getContentId", 
    "_getProductToken", 
    "_packTmanLocalTemplateToken", 
    "_packTmanTemplateToken", 
    "asyncGetToolTip", 
    "asyncPack", 
    "isAsync"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._TmanTemplateProductBonusPacker__getBonusImageName

- Kind: method
- Signature: (cls, recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "recruitInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._getProductToken

- Kind: method
- Signature: (cls, tokenName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._packTmanLocalTemplateToken

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tokenID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._packTmanTemplateToken

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker", 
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

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker.asyncGetToolTip

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker", 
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

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker.asyncPack

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker", 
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

### gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers._convertRentType

- Kind: function
- Signature: (gpRentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gpRentType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers._getOffersTokenStateData

- Kind: function
- Signature: (offers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "offers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.awards.packers.adisp_async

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

### gui.impl.lobby.awards.packers.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.createTooltipData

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

### gui.impl.lobby.awards.packers.getAdditionalAwardsBonusPacker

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
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.getDefaultBonusPackersMap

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

### gui.impl.lobby.awards.packers.getIconResourceName

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.getMultipleProductAwardsBonusPacker

- Kind: function
- Signature: (productCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "productCode"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.getNationLessName

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "recruitID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.getVehicleUIData

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/awards/packers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.awards.packers.makeTooltip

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

- gui.impl.lobby.awards.packers.AsyncBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.AsyncBonusUIPacker.requestData (Runtime class dictionary)
- gui.impl.lobby.awards.packers.AsyncBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.AsyncBonusUIPacker.requestToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.AsyncBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BaseBonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.packers.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.BonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.awards.packers.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.packers.Customization3Dand2DbonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.Customization3Dand2DbonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.awards.packers.Customization3Dand2DbonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.awards.packers.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.impl.lobby.awards.packers.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.awards.packers.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.awards.packers.CustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.awards.packers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.awards.packers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.awards.packers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.awards.packers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.awards.packers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.awards.packers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.awards.packers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.awards.packers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.awards.packers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.awards.packers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.fini (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.init (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.start (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.stop (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.awards.packers.IOffersDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IOffersDataProvider — DECLARES_PROPERTY → gui.impl.lobby.awards.packers.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.impl.lobby.awards.packers.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.packers.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.packers.IPurchaseCache.canBeRequestedFromProduct (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.packers.IPurchaseCache.fini (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.packers.IPurchaseCache.getCachedPurchase (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.packers.IPurchaseCache.getProductCode (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.packers.IPurchaseCache.init (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IPurchaseCache — DECLARES_METHOD → gui.impl.lobby.awards.packers.IPurchaseCache.requestPurchaseByID (Runtime class dictionary)
- gui.impl.lobby.awards.packers.IPurchaseCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._MultiAwardVehiclesBonusUIPacker__convertCompensationTooltip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._getVehicleCompensationTooltipContent (Runtime class dictionary)
- gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers.RentTypeEnum — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.awards.packers.RentType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.getIconBig (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.getIconSmall (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.getIsFromStorage (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.getIsVehicleOnChoice (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.getItem (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.getItemID (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.getUserName (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.getVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.getVehicleRentType (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.getVehicleRentValue (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.setIconBig (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.setIconSmall (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.setIsFromStorage (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.setIsVehicleOnChoice (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.setItem (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.setItemID (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.setUserName (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.setVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.setVehicleRentType (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.setVehicleRentValue (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — DECLARES_METHOD → gui.impl.lobby.awards.packers.RewardModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.awards.packers.RewardModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel (Runtime class __bases__)
- gui.impl.lobby.awards.packers.SupportedTokenTypes — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.awards.packers.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.awards.packers.TokenDataPrefetcher — DECLARES_METHOD → gui.impl.lobby.awards.packers.TokenDataPrefetcher.getImageData (Runtime class dictionary)
- gui.impl.lobby.awards.packers.TokenDataPrefetcher — DECLARES_METHOD → gui.impl.lobby.awards.packers.TokenDataPrefetcher.prefetch (Runtime class dictionary)
- gui.impl.lobby.awards.packers.TokenDataPrefetcher — INHERITS → gui.impl.lobby.awards.prefetch._IPrefetcher (Runtime class __bases__)
- gui.impl.lobby.awards.packers.TooltipData — DECLARES_METHOD → gui.impl.lobby.awards.packers.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.awards.packers.TooltipData — DECLARES_METHOD → gui.impl.lobby.awards.packers.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.awards.packers.TooltipData — DECLARES_METHOD → gui.impl.lobby.awards.packers.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.awards.packers.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.awards.packers.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.awards.packers.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.awards.packers.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.awards.packers.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.awards.packers.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.awards.packers.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.awards.packers.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.awards.packers.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.awards.packers.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.awards.packers.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker.isAsync (Runtime class dictionary)
- gui.impl.lobby.awards.packers._MultiProductAwardTokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._TmanTemplateProductBonusPacker__getBonusImageName (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._getProductToken (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._packTmanLocalTemplateToken (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker._packTmanTemplateToken (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker.asyncGetToolTip (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker.asyncPack (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker — DECLARES_METHOD → gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker.isAsync (Runtime class dictionary)
- gui.impl.lobby.awards.packers._TmanTemplateProductBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.awards.packers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.awards.packers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.awards.packers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.awards.packers — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.impl.lobby.awards.packers — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.awards.packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:19Z | runtime_introspection | Read-only REPL inventory: 166 symbols and 151 relationships.
