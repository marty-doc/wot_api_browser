# grinch_progression.gui.shared.gui_items.processors.processors runtime API

- Module: grinch_progression.gui.shared.gui_items.processors.processors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:20Z
- Symbols: 117
- Resources: 0

## Runtime symbols

### grinch_progression.gui.shared.gui_items.processors.processors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "Any", 
    "BATTLE_BONUS_X5_TOKEN", 
    "BigWorld", 
    "Dict", 
    "ICustomizationService", 
    "ISettingsCore", 
    "ISystemMessages", 
    "NOTIFICATION_RARITY_RANGE", 
    "NotificationPriorityLevel", 
    "OnceOnlyHints", 
    "OpenStepForChapter", 
    "Processor", 
    "QuestAchievesFormatter", 
    "R", 
    "Rarity", 
    "SCH_CLIENT_MSG_TYPE", 
    "SystemMessages", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getItemTypeID", 
    "makeError", 
    "showAttachmentRewardWindow"
  ]
}

### grinch_progression.gui.shared.gui_items.processors.processors.BATTLE_BONUS_X5_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### grinch_progression.gui.shared.gui_items.processors.processors.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService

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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService"
}

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService"
}

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore"
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore"
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore"
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore"
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore"
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages"
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.shared.gui_items.processors.processors.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.OnceOnlyHints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "ACCOUNT_BUTTON_HINT", 
    "ACHIEVEMENTS_HANGAR_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT", 
    "ACHIEVEMENTS_PROFILE_HINT_SMALL", 
    "AMMUNITION_FILTER_HINT", 
    "ANIMATED_DOGTAG_HANGAR_HINT", 
    "ANIMATED_DOGTAG_PROFILE_HINT", 
    "BADGE_PAGE_NEW_SUFFIX_BADGE_HINT", 
    "BATTLE_MATTERS_ENTRY_POINT_BUTTON_HINT", 
    "BATTLE_MATTERS_FIGHT_BUTTON_HINT", 
    "BATTLE_ROYALE_DYNAMIC_PLATOON_SUB_MODE_HINT", 
    "BATTLE_SESSION_UP_BUTTON_TOURNAMENT_HINT", 
    "BLUEPRINTS_RESEARCH_BUTTON_HINT", 
    "BLUEPRINTS_RESEARCH_CONVERT_BUTTON_HINT", 
    "BLUEPRINTS_SWITCHBUTTON_HINT", 
    "BLUEPRINTS_TECHTREE_CONVERT_BUTTON_HINT", 
    "BLUEPRINT_SCREEN_CONVERT_FRAGMENT_HINT", 
    "C11N_AUTOPROLONGATION_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_BUTTON_HINT", 
    "C11N_EDITABLE_STYLE_SLOT_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_BUTTON_HINT", 
    "C11N_PROGRESSION_REQUIRED_STYLE_SLOT_HINT", 
    "C11N_VEHICLE_LIST_HINT", 
    "COMPARE_MODIFICATIONS_PANEL_HINT", 
    "COMPARE_SPECIALIZATION_BUTTON_HINT", 
    "CREW_BOOKS_MENTORING_LICENSE_HINT", 
    "CREW_BOOKS_POST_PROGRESSION_HINT", 
    "CREW_OPERATION_BTN_HINT", 
    "CUSTOMIZATION_SLOTS_HINT", 
    "DOGTAG_HANGAR_HINT", 
    "DOGTAG_PROFILE_HINT", 
    "EPIC_RESERVES_SLOT_HINT", 
    "FALLOUT_QUESTS_TAB", 
    "FL_SCENARIO_HINT", 
    "FL_SCENARIO_HINT_SMALL", 
    "HANGAR_HAVE_NEW_BADGE_HINT", 
    "HANGAR_HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HANGAR_MANUAL_HINT", 
    "HAVE_NEW_BADGE_HINT", 
    "HAVE_NEW_SUFFIX_BADGE_HINT", 
    "HERO_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "HOLD_SHEET_HINT", 
    "MAPS_TRAINING_NEWBIE_HINT", 
    "MODERNIZED_SETUP_TAB_HINT", 
    "MODE_SELECTOR_WIDGETS_BTN_HINT", 
    "NEW_C11N_SECTION_HINT", 
    "OPT_DEV_DRAG_AND_DROP_HINT", 
    "PAUSE_HINT", 
    "PERSONAL_TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "PLATOON_BTN_HINT", 
    "RESEARCH_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "SESSION_STATS_OPEN_BTN_HINT", 
    "SESSION_STATS_SETTINGS_BTN_HINT", 
    "SHOP_TRADE_IN_HINT", 
    "SOUND_BUTTONEX_HINT", 
    "SUMMARY_CUSTOMIZATION_BUTTON_HINT", 
    "SWITCH_EQUIPMENT_AUXILIARY_LOADOUT_HINT", 
    "SWITCH_EQUIPMENT_ESSENTIALS_LOADOUT_HINT", 
    "TRADE_IN_VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VDAY_DIFFICULTY_HINT", 
    "VEHICLE_C11N_FILTER_HINT", 
    "VEHICLE_POST_PROGRESSION_ENTRY_POINT_HINT", 
    "VEHICLE_PREVIEW_MODULES_BUTTON_HINT", 
    "VEHICLE_PREVIEW_POST_PROGRESSION_BUTTON_HINT", 
    "VEH_COMPARE_CONFIG_HINT", 
    "WOTPLUS_HANGAR_HINT", 
    "WOTPLUS_PROFILE_HINT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OpenStepForChapter__settingsCore", 
    "_OpenStepForChapter__systemMessages", 
    "_errorHandler", 
    "_getItemsForNotification", 
    "_request", 
    "_successHandler", 
    "c11n"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/gui_items/processors/processors.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter._getItemsForNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/gui_items/processors/processors.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/gui_items/processors/processors.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/gui_items/processors/processors.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.Processor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.shared.gui_items.processors.processors.Processor._Processor__confirm

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.Processor", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.Processor._Processor__validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.Processor", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.Processor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.Processor._getResCodeHandler

- Kind: method
- Signature: (self, code, baseHandler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "baseHandler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.Processor._lockedVehicleHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.Processor._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.Processor._response

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "code", 
      "callback", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.Processor._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.Processor.addPlugin

- Kind: method
- Signature: (self, plugin)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugin"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.Processor.addPlugins

- Kind: method
- Signature: (self, plugins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "plugins"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.Processor.getPluginsByType

- Kind: method
- Signature: (self, pluginType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.Processor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pluginType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.Processor.request

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.Processor", 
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

### grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_QuestAchievesFormatter__extractBadges", 
    "_QuestAchievesFormatter__extractPets", 
    "_QuestAchievesFormatter__goodiesCache", 
    "_QuestAchievesFormatter__lobbyContext", 
    "_QuestAchievesFormatter__lootboxSystem", 
    "_QuestAchievesFormatter__makeQuestsAchieve", 
    "_SEPARATOR", 
    "_c11nService", 
    "_extractAchievements", 
    "_itemsCache", 
    "_processDogTags", 
    "_processLootBoxToken", 
    "_processTokens", 
    "formatQuestAchieves", 
    "getFormattedAchieves"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter._QuestAchievesFormatter__extractPets

- Kind: method
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve

- Kind: method
- Signature: (cls, key, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 147531, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4726, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter._extractAchievements

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter._processDogTags

- Kind: method
- Signature: (cls, dogTags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "dogTags"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter._processLootBoxToken

- Kind: method
- Signature: (cls, tokenID, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "count"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4650, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter._processTokens

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "data"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter.formatQuestAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter.getFormattedAchieves

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "data", 
      "asBattleFormatter", 
      "processCustomizations", 
      "processTokens"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 4331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.Rarity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "FILTERABLE", 
    "LEGENDARY", 
    "RARE", 
    "UI_EFFECT", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_progression.gui.shared.gui_items.processors.processors.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch_progression.gui.shared.gui_items.processors.processors.getItemTypeID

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

### grinch_progression.gui.shared.gui_items.processors.processors.makeError

- Kind: function
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "userMsg", 
      "msgType", 
      "auxData", 
      "msgData", 
      "msgPriority"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "<default:enumerations.EnumItem>", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_progression.gui.shared.gui_items.processors.processors.showAttachmentRewardWindow

- Kind: function
- Signature: (element, isFirstEntry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "element", 
      "isFirstEntry"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/shared/event_dispatcher.py", 
    "first_line": 77, 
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

- grinch_progression.gui.shared.gui_items.processors.processors.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- grinch_progression.gui.shared.gui_items.processors.processors.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.buyItems (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.closeCustomization (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.createCtx (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.destroyCtx (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.fini (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getAnchorParams (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getCamouflages (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getCtx (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getHightlighter (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getItemByCD (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getItemByID (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getItems (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getPaints (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getSelectionMode (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getStyles (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.highlightRegions (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.init (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.isRegionSelected (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.resetHighlighting (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.selectRegions (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.sellItem (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.setDOFenabled (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.setDOFparams (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.showCustomization (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.startHighlighter (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.stopHighlighter (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_PROPERTY → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.isOver3dScene (Runtime property descriptor)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — DECLARES_PROPERTY → grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- grinch_progression.gui.shared.gui_items.processors.processors.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.applySetting (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.applySettings (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.applyStorages (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.clear (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.clearStorages (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.confirmChanges (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.fini (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.getApplyMethod (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.getSetting (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.init (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.isSettingChanged (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.packSettings (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.previewSetting (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.revertSettings (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_PROPERTY → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.interfaceScale (Runtime property descriptor)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_PROPERTY → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.isReady (Runtime property descriptor)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_PROPERTY → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.options (Runtime property descriptor)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_PROPERTY → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.serverSettings (Runtime property descriptor)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — DECLARES_PROPERTY → grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore.storages (Runtime property descriptor)
- grinch_progression.gui.shared.gui_items.processors.processors.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages.destroy (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages.init (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages.pushMessage (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages — DECLARES_PROPERTY → grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages.proto (Runtime property descriptor)
- grinch_progression.gui.shared.gui_items.processors.processors.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.shared.gui_items.processors.processors.NotificationPriorityLevel — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.shared.gui_items.processors.processors.OnceOnlyHints — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter._errorHandler (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter._getItemsForNotification (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter._request (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter._successHandler (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.OpenStepForChapter — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- grinch_progression.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.Processor._Processor__confirm (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.Processor._Processor__validate (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.Processor._errorHandler (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.Processor._getResCodeHandler (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.Processor._lockedVehicleHandler (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.Processor._request (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.Processor._response (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.Processor._successHandler (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.Processor.addPlugin (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.Processor.addPlugins (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.Processor.getPluginsByType (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.Processor — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.Processor.request (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.Processor — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter._QuestAchievesFormatter__extractBadges (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter._QuestAchievesFormatter__extractPets (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter._QuestAchievesFormatter__makeQuestsAchieve (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter._extractAchievements (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter._processDogTags (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter._processLootBoxToken (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter._processTokens (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter.formatQuestAchieves (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter — DECLARES_METHOD → grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter.getFormattedAchieves (Runtime class dictionary)
- grinch_progression.gui.shared.gui_items.processors.processors.QuestAchievesFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.shared.gui_items.processors.processors.Rarity — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.shared.gui_items.processors.processors.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch_progression.gui.shared.gui_items.processors.processors.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- grinch_progression.gui.shared.gui_items.processors.processors — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch_progression.gui.shared.gui_items.processors.processors — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- grinch_progression.gui.shared.gui_items.processors.processors — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- grinch_progression.gui.shared.gui_items.processors.processors — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:20Z | runtime_introspection | Read-only REPL inventory: 117 symbols and 118 relationships.
