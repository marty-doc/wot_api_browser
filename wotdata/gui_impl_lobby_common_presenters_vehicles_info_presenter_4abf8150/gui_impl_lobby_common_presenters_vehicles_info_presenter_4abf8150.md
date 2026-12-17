# gui.impl.lobby.common.presenters.vehicles_info_presenter runtime API

- Module: gui.impl.lobby.common.presenters.vehicles_info_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:24Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### gui.impl.lobby.common.presenters.vehicles_info_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ICustomizationService", 
    "IRentalsController", 
    "VehiclesInfoModel", 
    "VehiclesInfoPresenter", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "isValidVehicleForComparing", 
    "itervalues", 
    "json", 
    "math", 
    "typing"
  ]
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService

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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService", 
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

### gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController.filterRentPackages

- Kind: method
- Signature: (self, rentPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentPrices"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController.getRentPackagesInfo

- Kind: method
- Signature: (self, rentPrices, currentRentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rentPrices", 
      "currentRentInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController.getRentPriceOfPackage

- Kind: method
- Signature: (self, vehicle, rentType, packageID, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "rentType", 
      "packageID", 
      "package"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getVehicles", 
    "getVehiclesType", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicles_info_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicles_info_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel.getVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicles_info_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel.setVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/hangar/sub_views/vehicles_info_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehiclesInfoPresenter__customizationService", 
    "_VehiclesInfoPresenter__fillVehicles", 
    "_VehiclesInfoPresenter__onUpdateVehicles", 
    "_VehiclesInfoPresenter__rentalsCtrl", 
    "_VehiclesInfoPresenter__setItem", 
    "_VehiclesInfoPresenter__setupVehicles", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._toModelItem

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/presenters/vehicles_info_presenter.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent"
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.isValidVehicleForComparing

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/veh_comparison_basket.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.common.presenters.vehicles_info_presenter.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.buyItems (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.createCtx (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.fini (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCtx (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getItems (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getPaints (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getStyles (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.init (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.sellItem (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.IRentalsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel._initialize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel.getVehicles (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel.getVehiclesType (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel.setVehicles (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__fillVehicles (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__onUpdateVehicles (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setItem (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._VehiclesInfoPresenter__setupVehicles (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter._toModelItem (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.VehiclesInfoPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.common.presenters.vehicles_info_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.common.presenters.vehicles_info_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.vehicles_info_presenter — IMPORTS → json (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.vehicles_info_presenter — IMPORTS → math (Runtime module namespace reference)
- gui.impl.lobby.common.presenters.vehicles_info_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:24Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 94 relationships.
