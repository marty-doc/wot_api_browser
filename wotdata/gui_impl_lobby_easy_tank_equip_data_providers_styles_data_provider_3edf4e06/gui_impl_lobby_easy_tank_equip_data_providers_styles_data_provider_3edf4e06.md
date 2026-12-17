# gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider runtime API

- Module: gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:49Z
- Symbols: 171
- Resources: 0

## Runtime symbols

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BaseDataProvider", 
    "C11N_ITEM_TYPE_MAP", 
    "EMPTY_ITEM_ID", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IEventsCache", 
    "ITEM_PRICE_ZERO", 
    "PresetInfo", 
    "ProposalDisableReason", 
    "REQ_CRITERIA", 
    "SeasonType", 
    "StylesDataProvider", 
    "StylesPresetInfo", 
    "TYPE_CHECKING", 
    "dependency", 
    "first", 
    "getStyledModeRequestData", 
    "random", 
    "vehicles"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_getCurrentPresetInfo", 
    "_getPresetDataForApplying", 
    "applyNewPresetOnVehicle", 
    "finalize", 
    "getBalanceRemains", 
    "getCardLogStatus", 
    "getCurrentPresetItemsIds", 
    "getPresetDataForApplying", 
    "getPresetPrice", 
    "getPresets", 
    "initialize", 
    "isCurrentPresetDisableReasonChanged", 
    "isCurrentPresetDisabled", 
    "isCurrentPresetDisabledForApplying", 
    "isProposalDisabled", 
    "isProposalSelected", 
    "presets", 
    "revertChangesFromSelectedPreset", 
    "saveAccountSettings", 
    "selectProposal", 
    "selectStatusChanged", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "switchPreset", 
    "updateBalance", 
    "updatePresets"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider._getCurrentPresetInfo

- Kind: method
- Signature: (self, defaultIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider._getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.applyNewPresetOnVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.getBalanceRemains

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.getCardLogStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.getCurrentPresetItemsIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.getPresetPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.getPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.isCurrentPresetDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.isProposalDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.isProposalSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider"
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.presets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider"
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.revertChangesFromSelectedPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.saveAccountSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.selectProposal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.selectStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.setValuesFromCurrentPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.swapSlots

- Kind: method
- Signature: (self, firstSlot, secondSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "firstSlot", 
      "secondSlot"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.switchPreset

- Kind: method
- Signature: (self, presetIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presetIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.updateBalance

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "balance"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.updatePresets

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/base_data_provider.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.EMPTY_ITEM_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.GUI_ITEM_TYPE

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

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "season", 
      "modeId", 
      "tabId", 
      "source", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "areaId", 
      "slotId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemTypeID", 
      "itemCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService"
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService"
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "outfit", 
      "style", 
      "vehCD", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "regionsMask"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "count", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "vehInvID", 
      "callback", 
      "season", 
      "modeId", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/customization.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache"
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache"
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache"
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache"
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache"
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.PresetInfo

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

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ProposalDisableReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BUILT_IN_STYLE", 
    "NONE", 
    "NOT_FORMED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA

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

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA", 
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

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.SeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.SeasonType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "arenaKind"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_constants.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "PRESETS_COUNT", 
    "_StylesDataProvider__applyCamouflageTTC", 
    "_StylesDataProvider__c11nService", 
    "_StylesDataProvider__eventsCache", 
    "_StylesDataProvider__getAvailableStyles", 
    "_StylesDataProvider__getPresetsInfo", 
    "_StylesDataProvider__getRandomStyles", 
    "_StylesDataProvider__getStyleRequestData", 
    "_StylesDataProvider__getStylesPresetInfo", 
    "_StylesDataProvider__isStyleInstalled", 
    "_StylesDataProvider__setStylesPresets", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "revertChangesFromSelectedPreset", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__applyCamouflageTTC

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__getAvailableStyles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__getPresetsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__getRandomStyles

- Kind: method
- Signature: (styles, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "styles", 
      "count"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__getStyleRequestData

- Kind: method
- Signature: (self, vehicle, vehicleCD, style, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "vehicleCD", 
      "style", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__getStylesPresetInfo

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__isStyleInstalled

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__setStylesPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._getPresetDataForApplying

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.getCurrentPresetItemsIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.getPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.revertChangesFromSelectedPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.setValuesFromCurrentPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.swapSlots

- Kind: method
- Signature: (self, firstSlot, secondSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "firstSlot", 
      "secondSlot"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.updatePresets

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/easy_tank_equip/data_providers/styles_data_provider.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesPresetInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.PresetInfo"
  ]
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.getStyledModeRequestData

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider._getCurrentPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.applyNewPresetOnVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.getBalanceRemains (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.getCardLogStatus (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.getPresetPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.isCurrentPresetDisableReasonChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.isCurrentPresetDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.isCurrentPresetDisabledForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.isProposalDisabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.selectProposal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.selectStatusChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.switchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.updateBalance (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.isProposalSelected (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider.presets (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.BaseDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.PresetInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.ProposalDisableReason — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.SeasonType — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__applyCamouflageTTC (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__getAvailableStyles (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__getPresetsInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__getRandomStyles (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__getStyleRequestData (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__getStylesPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._StylesDataProvider__setStylesPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — DECLARES_METHOD → gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesDataProvider — INHERITS → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider.StylesPresetInfo — INHERITS → gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.PresetInfo (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.data_providers.styles_data_provider — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:49Z | runtime_introspection | Read-only REPL inventory: 171 symbols and 169 relationships.
