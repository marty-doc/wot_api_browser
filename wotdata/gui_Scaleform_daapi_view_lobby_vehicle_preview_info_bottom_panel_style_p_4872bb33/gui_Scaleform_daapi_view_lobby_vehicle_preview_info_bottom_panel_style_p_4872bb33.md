# gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:36:37Z
- Symbols: 150
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BattlePassEvent", 
    "EVENT_BUS_SCOPE", 
    "ICustomizationService", 
    "IHangarSpace", 
    "ProgressionStylesBuyingPanelModel", 
    "ProgressionStylesBuyingPanelView", 
    "R", 
    "SwitcherType", 
    "VehiclePreviewBottomPanelStyleProgression", 
    "VehiclePreviewBottomPanelStyleProgressionMeta", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "g_currentPreviewVehicle", 
    "g_eventBus"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.BattlePassEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AWARD_VIEW_CLOSE", 
    "BUYING_THINGS", 
    "ON_FINISH_BATTLE_PASS_PURCHASE", 
    "ON_PAUSE", 
    "ON_PREVIEW_PROGRESSION_STYLE_CLOSE", 
    "ON_PURCHASE_LEVELS"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getCurrentLevel", 
    "getIsBulletsBeforeCurrentDisabled", 
    "getIsReady", 
    "getNumberOfBullets", 
    "getSelectedLevel", 
    "getStyleID", 
    "getSwitcherType", 
    "onChange", 
    "setCurrentLevel", 
    "setIsBulletsBeforeCurrentDisabled", 
    "setIsReady", 
    "setNumberOfBullets", 
    "setSelectedLevel", 
    "setStyleID", 
    "setSwitcherType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/buying_panel/progression_styles_buying_panel_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/buying_panel/progression_styles_buying_panel_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getIsBulletsBeforeCurrentDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/buying_panel/progression_styles_buying_panel_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getIsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/buying_panel/progression_styles_buying_panel_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getNumberOfBullets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/buying_panel/progression_styles_buying_panel_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getSelectedLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/buying_panel/progression_styles_buying_panel_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getStyleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/buying_panel/progression_styles_buying_panel_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getSwitcherType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/buying_panel/progression_styles_buying_panel_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setCurrentLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/buying_panel/progression_styles_buying_panel_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setIsBulletsBeforeCurrentDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/buying_panel/progression_styles_buying_panel_model.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setIsReady

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/buying_panel/progression_styles_buying_panel_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setNumberOfBullets

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/buying_panel/progression_styles_buying_panel_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setSelectedLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/buying_panel/progression_styles_buying_panel_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setStyleID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/buying_panel/progression_styles_buying_panel_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setSwitcherType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_preview/buying_panel/progression_styles_buying_panel_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ProgressionStylesBuyingPanelView__availableLevel", 
    "_ProgressionStylesBuyingPanelView__ctx", 
    "_ProgressionStylesBuyingPanelView__customizationService", 
    "_ProgressionStylesBuyingPanelView__hangarSpace", 
    "_ProgressionStylesBuyingPanelView__onChange", 
    "_ProgressionStylesBuyingPanelView__onVehicleChangeStarted", 
    "_ProgressionStylesBuyingPanelView__onVehicleChanged", 
    "_ProgressionStylesBuyingPanelView__onVehicleLoadFinished", 
    "_ProgressionStylesBuyingPanelView__onVehicleLoadStarted", 
    "_ProgressionStylesBuyingPanelView__styleLevel", 
    "_ProgressionStylesBuyingPanelView__unsubscribeEntity", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "setAvailableLevel", 
    "setCtx", 
    "setStyleLevel", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onChange

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleLoadFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleLoadStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__unsubscribeEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.setAvailableLevel

- Kind: method
- Signature: (self, availableLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "availableLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.setCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.setStyleLevel

- Kind: method
- Signature: (self, styleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.SwitcherType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DIGITAL", 
    "TEXT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_makeInjectView", 
    "setAvailableLevel", 
    "setBackAlias", 
    "setBackCallback", 
    "setCtx", 
    "setStyleLevel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehiclePreviewBottomPanelStyleProgressionMeta.VehiclePreviewBottomPanelStyleProgressionMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setAvailableLevel

- Kind: method
- Signature: (self, availableLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "availableLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setBackAlias

- Kind: method
- Signature: (self, backAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "backAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setBackCallback

- Kind: method
- Signature: (self, backCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "backCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setStyleLevel

- Kind: method
- Signature: (self, styleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/info/bottom_panel_style_progression.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgressionMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.BattlePassEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.inited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.space (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spaceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.spacePath (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getIsBulletsBeforeCurrentDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getIsReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getNumberOfBullets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getSelectedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getStyleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.getSwitcherType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setIsBulletsBeforeCurrentDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setIsReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setNumberOfBullets (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setSelectedLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setStyleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel.setSwitcherType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleLoadFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__onVehicleLoadStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._ProgressionStylesBuyingPanelView__unsubscribeEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._onLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.setAvailableLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.setCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.setStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ProgressionStylesBuyingPanelView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.SwitcherType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgressionMeta — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression._makeInjectView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setAvailableLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setBackAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setBackCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression.setStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.VehiclePreviewBottomPanelStyleProgression — INHERITS → gui.Scaleform.daapi.view.meta.VehiclePreviewBottomPanelStyleProgressionMeta.VehiclePreviewBottomPanelStyleProgressionMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewFlags — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewFlags.getViewType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createPopOver (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createToolTip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.flags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.layoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.model (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.proxy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.info.bottom_panel_style_progression — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:36:37Z | runtime_introspection | Read-only REPL inventory: 150 symbols and 152 relationships.
