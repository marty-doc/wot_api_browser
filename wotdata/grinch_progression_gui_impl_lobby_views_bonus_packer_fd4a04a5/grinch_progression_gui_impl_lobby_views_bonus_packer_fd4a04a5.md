# grinch_progression.gui.impl.lobby.views.bonus_packer runtime API

- Module: grinch_progression.gui.impl.lobby.views.bonus_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:14Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### grinch_progression.gui.impl.lobby.views.bonus_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ATTACHMENT_RARITY_TO_GP_RARITY", 
    "ICustomizationService", 
    "IconBonusModel", 
    "RewardRarity", 
    "RewardsModel", 
    "absolute_import", 
    "dependency", 
    "first", 
    "getDefaultBonusPacker", 
    "getItemTypeID", 
    "getNonQuestBonuses", 
    "typing", 
    "updateRewardBonuses"
  ]
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService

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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService"
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService"
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService", 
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

### grinch_progression.gui.impl.lobby.views.bonus_packer.IconBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.IconBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.IconBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/icon_bonus_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.IconBonusModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.IconBonusModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/icon_bonus_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.IconBonusModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.IconBonusModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/missions/bonuses/icon_bonus_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardRarity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMMON", 
    "EPIC", 
    "RARE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getAmount", 
    "getDescription", 
    "getIconName", 
    "getId", 
    "getName", 
    "getPrice", 
    "getRarity", 
    "getState", 
    "getStep", 
    "setAmount", 
    "setDescription", 
    "setIconName", 
    "setId", 
    "setName", 
    "setPrice", 
    "setRarity", 
    "setState", 
    "setStep"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getRarity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getStep

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setIconName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setRarity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setStep

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/gen/view_models/views/lobby/views/rewards_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.first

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

### grinch_progression.gui.impl.lobby.views.bonus_packer.getDefaultBonusPacker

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
    "first_line": 1506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.getItemTypeID

- Kind: function
- Signature: (bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.impl.lobby.views.bonus_packer.getNonQuestBonuses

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

### grinch_progression.gui.impl.lobby.views.bonus_packer.updateRewardBonuses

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

- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.buyItems (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.closeCustomization (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.createCtx (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.destroyCtx (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.fini (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getAnchorParams (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getCamouflages (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getCtx (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getHightlighter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getItemByCD (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getItemByID (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getItems (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getPaints (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getSelectionMode (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getStyles (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.highlightRegions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.init (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.isRegionSelected (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.resetHighlighting (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.selectRegions (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.sellItem (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.setDOFenabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.setDOFparams (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.showCustomization (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.startHighlighter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.stopHighlighter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.isOver3dScene (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — DECLARES_PROPERTY → grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- grinch_progression.gui.impl.lobby.views.bonus_packer.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.bonus_packer.IconBonusModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.IconBonusModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.IconBonusModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.IconBonusModel.getIcon (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.IconBonusModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.IconBonusModel.setIcon (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.IconBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardRarity — INHERITS → enum.Enum (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel._initialize (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getAmount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getIconName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getId (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getRarity (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.getStep (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setAmount (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setDescription (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setIconName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setId (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setName (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setPrice (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setRarity (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setState (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — DECLARES_METHOD → grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel.setStep (Runtime class dictionary)
- grinch_progression.gui.impl.lobby.views.bonus_packer.RewardsModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- grinch_progression.gui.impl.lobby.views.bonus_packer — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.impl.lobby.views.bonus_packer — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:14Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 77 relationships.
