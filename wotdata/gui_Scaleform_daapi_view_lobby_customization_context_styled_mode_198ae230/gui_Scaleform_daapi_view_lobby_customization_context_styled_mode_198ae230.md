# gui.Scaleform.daapi.view.lobby.customization.context.styled_mode runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.context.styled_mode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:30:35Z
- Symbols: 244
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "Area", 
    "C11nId", 
    "CLIENT_COMMAND_SOURCES", 
    "CustomizationMode", 
    "CustomizationOutfit", 
    "CustomizationSlotUpdateVO", 
    "CustomizationsSeller", 
    "GUI_ITEM_TYPE", 
    "HINT_SHOWN_STATUS", 
    "ISettingsCore", 
    "OnceOnlyHints", 
    "Outfit", 
    "OutfitApplier", 
    "OutfitInfo", 
    "SeasonType", 
    "StyledMode", 
    "VehicleAutoStyleEquipProcessor", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "customizationSlotIdToUid", 
    "dependency", 
    "fitOutfit", 
    "g_currentVehicle", 
    "getCurrentVehicleAvailableRegionsMap", 
    "getEditableStyleOutfitDiff", 
    "getStyleProgressionOutfit", 
    "getStylePurchaseItems", 
    "getStyledModeRequestData", 
    "logging", 
    "parseCompDescr", 
    "removeItemFromEditableStyle", 
    "typing", 
    "wrappedProcess"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Area

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

C11nId(areaId, slotType, regionIdx)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "areaId", 
    "regionIdx", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new C11nId object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new C11nId object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId.areaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId.regionIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId.slotType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CLIENT_COMMAND_SOURCES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "RANGE", 
    "RENTED_STYLE_RADIAL_MENU", 
    "UNDEFINED"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 86, 
  "attribute_names": [
    "_applyItems", 
    "_cancelChanges", 
    "_configureAttachmentComponent", 
    "_events", 
    "_fillOutfits", 
    "_fitOutfits", 
    "_getAnchorVOs", 
    "_getAppliedItems", 
    "_getCommonComponent", 
    "_getOutfitForSlot", 
    "_getRequestData", 
    "_hangarSpace", 
    "_installCommonItem", 
    "_installItem", 
    "_isOutfitsEmpty", 
    "_isOutfitsModified", 
    "_itemsCache", 
    "_onSpaceDestroy", 
    "_onStart", 
    "_onStop", 
    "_onVehicleChangeStarted", 
    "_playInstallEffect", 
    "_removeCommonItem", 
    "_removeHiddenFromOutfit", 
    "_removeItem", 
    "_selectCommonItem", 
    "_selectItem", 
    "_selectSlot", 
    "_sellItem", 
    "_service", 
    "_soundEventChecker", 
    "_unselectItem", 
    "_unselectSlot", 
    "_validateItem", 
    "applyItems", 
    "cancelChanges", 
    "changeAttachmentScale", 
    "changeTab", 
    "currentOutfit", 
    "fini", 
    "getAnchorParams", 
    "getAnchorVOs", 
    "getAppliedItems", 
    "getComponentFromSlot", 
    "getDependenciesData", 
    "getItemAppliedCount", 
    "getItemFromSlot", 
    "getItemInventoryCount", 
    "getModifiedOutfit", 
    "getModifiedOutfits", 
    "getOriginalOutfit", 
    "getOriginalOutfits", 
    "getOutfitsInfo", 
    "getOutfitsLockedItemsCount", 
    "getPurchaseLimit", 
    "getSlotDataFromSlot", 
    "installItem", 
    "isInited", 
    "isOutfitsEmpty", 
    "isOutfitsHasLockedItems", 
    "isOutfitsModified", 
    "isRegion", 
    "onVehicleChangeStarted", 
    "originalOutfits", 
    "outfits", 
    "prevTabId", 
    "removeFromSlots", 
    "removeItem", 
    "removeItemsFromSeason", 
    "returnToPreviousTab", 
    "rotateAttachment", 
    "season", 
    "selectItem", 
    "selectSlot", 
    "selectedItem", 
    "selectedSlot", 
    "sellItem", 
    "slotType", 
    "source", 
    "start", 
    "stop", 
    "tabId", 
    "tabs", 
    "unselectItem", 
    "unselectSlot", 
    "updateOutfits"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._applyItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._cancelChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._configureAttachmentComponent

- Kind: method
- Signature: (self, component, item, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "component", 
      "item", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 838, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._fillOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._fitOutfits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modifiedOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 821, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getAnchorVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getAppliedItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOriginal"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getCommonComponent

- Kind: method
- Signature: (self, item, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getOutfitForSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getRequestData

- Kind: method
- Signature: (self, purchaseItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "purchaseItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._installCommonItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCD", 
      "slotId", 
      "season", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._installItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCD", 
      "slotId", 
      "season", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._isOutfitsEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._isOutfitsModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onSpaceDestroy

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 817, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._playInstallEffect

- Kind: method
- Signature: (self, item, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._removeCommonItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._removeHiddenFromOutfit

- Kind: method
- Signature: (self, outfit, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "outfit", 
      "vehicleIntCD"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._selectCommonItem

- Kind: method
- Signature: (self, intCD, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._selectItem

- Kind: method
- Signature: (self, intCD, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._selectSlot

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._sellItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._unselectItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._unselectSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._validateItem

- Kind: method
- Signature: (self, item, slotId, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.applyItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.cancelChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.changeAttachmentScale

- Kind: method
- Signature: (self, slotId, scaleFactorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "scaleFactorId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.changeTab

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabId", 
      "itemCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.currentOutfit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getAnchorParams

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getAnchorVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getAppliedItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOriginal"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getComponentFromSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getDependenciesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getItemAppliedCount

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getItemFromSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getItemInventoryCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "excludeBase"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getModifiedOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getModifiedOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOriginalOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOriginalOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOutfitsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOutfitsLockedItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getPurchaseLimit

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getSlotDataFromSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.installItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "intCD", 
      "slotId", 
      "season", 
      "component", 
      "refresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isOutfitsEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isOutfitsHasLockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isOutfitsModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isRegion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.originalOutfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.prevTabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.removeFromSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotIds", 
      "season"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "season", 
      "refresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.removeItemsFromSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "season", 
      "filterMethod", 
      "refresh", 
      "revertToPrevious"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.returnToPreviousTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.rotateAttachment

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.season

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectSlot

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectedItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectedSlot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.sellItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.slotType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabId", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.tabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.unselectItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.unselectSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isResetCamera"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.updateOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/customization_mode.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "applyAreaBitmaskToDict", 
    "applyDiff", 
    "attachments", 
    "camouflages", 
    "countComponents", 
    "customType", 
    "decals", 
    "dismountComponents", 
    "dismountUnsuitableComponents", 
    "empty", 
    "fields", 
    "getDiff", 
    "getGunInsignias", 
    "getInvisibilityCamouflageId", 
    "insignias", 
    "makeCompDescr", 
    "modifications", 
    "paints", 
    "personal_numbers", 
    "projection_decals", 
    "removeComponent", 
    "removeComponents", 
    "sequences", 
    "serial_number", 
    "shrinkAreaBitmask", 
    "slotIdToDict", 
    "stat_trackers", 
    "styleId", 
    "styleProgressionLevel", 
    "wipe"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.applyAreaBitmaskToDict

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.applyDiff

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "outfit", 
      "ignoreStyleDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.countComponents

- Kind: method
- Signature: (self, componentId, typeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentId", 
      "typeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.dismountComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "applyArea", 
      "dismountTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.dismountUnsuitableComponents

- Kind: method
- Signature: (self, vehDescr, oldVehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "oldVehDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.empty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.getDiff

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.getGunInsignias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.getInvisibilityCamouflageId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.makeCompDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.removeComponent

- Kind: method
- Signature: (self, componentId, typeId, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "componentId", 
      "typeId", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.removeComponents

- Kind: method
- Signature: (self, typeIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeIds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.shrinkAreaBitmask

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.slotIdToDict

- Kind: method
- Signature: (components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.wipe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "gameParams", 
      "cache", 
      "getGroupedComponentPrice", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/serializable_types/customizations/customization_outfit.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CustomizationSlotUpdateVO(slotId, itemIntCD, uid)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "itemIntCD", 
    "slotId", 
    "uid"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationSlotUpdateVO object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationSlotUpdateVO object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO.itemIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO.slotId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO.uid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_getMsgCtx", 
    "_getTotalPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._getTotalPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.HINT_SHOWN_STATUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore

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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OnceOnlyHints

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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_Outfit__getTypeRegions", 
    "_Outfit__itemsCounter", 
    "_Outfit__styleProgressionLevel", 
    "_Outfit__styleSerialNumber", 
    "_construct", 
    "_containers", 
    "_id", 
    "_originalCDT", 
    "_styleDescr", 
    "_validateVehicle", 
    "_vehicleCD", 
    "adjust", 
    "chassis", 
    "clear", 
    "containers", 
    "copy", 
    "customizationDisplayType", 
    "diff", 
    "discard", 
    "getContainer", 
    "gun", 
    "has", 
    "hull", 
    "id", 
    "invalidate", 
    "invalidateItemsCounter", 
    "isEmpty", 
    "isEqual", 
    "items", 
    "itemsCounter", 
    "itemsFull", 
    "misc", 
    "modelsSet", 
    "originalCustomizationDisplayType", 
    "pack", 
    "patch", 
    "progressionLevel", 
    "removePreview", 
    "removeStyle", 
    "serialNumber", 
    "setContainer", 
    "setProgressionLevel", 
    "setSerialNumber", 
    "slots", 
    "slotsData", 
    "style", 
    "turret", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.HasStrCD"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit._Outfit__getTypeRegions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDescriptor", 
      "type", 
      "vehiclePartIds"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit._construct

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit._validateVehicle

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.containers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.customizationDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.getContainer

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.has

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.invalidateItemsCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.itemsCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.itemsFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.misc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.originalCustomizationDisplayType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.patch

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.progressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.removePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.removeStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.setContainer

- Kind: method
- Signature: (self, areaID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "areaID", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.setProgressionLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.setSerialNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.slots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.slotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.vehicleCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_errorHandler", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/common.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

OutfitInfo(original, modified)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modified", 
    "original"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new OutfitInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new OutfitInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo.modified

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo.original

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.SeasonType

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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.SeasonType", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "STYLE_SLOT", 
    "_applyItems", 
    "_cancelChanges", 
    "_fillOutfits", 
    "_getAnchorVOs", 
    "_getAppliedItems", 
    "_getRequestData", 
    "_installItem", 
    "_isOutfitsEmpty", 
    "_isOutfitsModified", 
    "_onStart", 
    "_onVehicleChangeStarted", 
    "_removeItem", 
    "_selectItem", 
    "_sellItem", 
    "_settingsCore", 
    "changeAutoRent", 
    "changeStyleProgressionLevel", 
    "clearStyle", 
    "getDependenciesData", 
    "getPurchaseItems", 
    "getStyleInfo", 
    "getStyleProgressionLevel", 
    "isAutoRentEnabled", 
    "modifiedStyle", 
    "originalStyle", 
    "prolongRent", 
    "removeStyle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._applyItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._cancelChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._fillOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._getAnchorVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._getAppliedItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOriginal"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._getRequestData

- Kind: method
- Signature: (self, purchaseItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "purchaseItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._installItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCD", 
      "slotId", 
      "season", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._isOutfitsEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._isOutfitsModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._onStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "season"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._selectItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._sellItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.changeAutoRent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.changeStyleProgressionLevel

- Kind: method
- Signature: (self, toLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.clearStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getDependenciesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getPurchaseItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getStyleInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getStyleProgressionLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.isAutoRentEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.modifiedStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.originalStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.prolongRent

- Kind: method
- Signature: (self, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "style"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.removeStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "refresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/styled_mode.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.VehicleAutoStyleEquipProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode._logger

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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.adisp_async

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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.adisp_process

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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.customizationSlotIdToUid

- Kind: function
- Signature: (slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.fitOutfit

- Kind: function
- Signature: (outfit, availableRegionsMap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "outfit", 
      "availableRegionsMap"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.getCurrentVehicleAvailableRegionsMap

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.getEditableStyleOutfitDiff

- Kind: function
- Signature: (outfit, baseOutfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "outfit", 
      "baseOutfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.getStyleProgressionOutfit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "outfit", 
      "toLevel", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/vehicle_systems/camouflages.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.getStylePurchaseItems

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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.getStyledModeRequestData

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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.parseCompDescr

- Kind: function
- Signature: (customizationElementCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "customizationElementCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/__init__.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.removeItemFromEditableStyle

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

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_adisp_process__hideWaiting", 
    "_adisp_process__nextWaiting", 
    "_adisp_process__stepCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess._adisp_process__hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess._adisp_process__nextWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess._adisp_process__stepCallback

- Kind: method
- Signature: (self, isStop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStop"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 45, 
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

- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Area — INHERITS → vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.C11nId — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._configureAttachmentComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._fillOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._fitOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getCommonComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getOutfitForSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._getRequestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._installCommonItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onSpaceDestroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onStop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._playInstallEffect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._removeCommonItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._removeHiddenFromOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._selectCommonItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._validateItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.changeAttachmentScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.changeTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getComponentFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getDependenciesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getItemAppliedCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getItemFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getItemInventoryCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getModifiedOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getModifiedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOriginalOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOriginalOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOutfitsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getOutfitsLockedItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getPurchaseLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.getSlotDataFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isOutfitsHasLockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.removeFromSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.removeItemsFromSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.returnToPreviousTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.rotateAttachment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.updateOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode._events (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.currentOutfit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.isRegion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.originalOutfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.prevTabId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.season (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectedItem (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.selectedSlot (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.source (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.tabId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode.tabs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationMode — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.applyAreaBitmaskToDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.applyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.countComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.dismountComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.dismountUnsuitableComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.getDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.getGunInsignias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.getInvisibilityCamouflageId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.makeCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.removeComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.removeComponents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.shrinkAreaBitmask (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.slotIdToDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.wipe (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit.empty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationOutfit — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO.itemIntCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO.slotId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO.uid (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationSlotUpdateVO — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._getMsgCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._getTotalPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.CustomizationsSeller — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OnceOnlyHints — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitApplier — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo.modified (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo.original (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.OutfitInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit._construct (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit._validateVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.adjust (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.containers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.customizationDisplayType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.diff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.discard (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.has (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.invalidateItemsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.isEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.isEqual (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.itemsFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.pack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.patch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.removePreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.removeStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.setContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.setProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.setSerialNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.slots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.slotsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.hull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.id (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.itemsCounter (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.misc (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.modelsSet (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.progressionLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.serialNumber (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.style (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit.vehicleCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.Outfit — INHERITS → gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.SeasonType — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._fillOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._getRequestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._onStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode._sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.changeAutoRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.changeStyleProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.clearStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getDependenciesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getPurchaseItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getStyleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.getStyleProgressionLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.isAutoRentEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.prolongRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.removeStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.modifiedStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode.originalStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.StyledMode — INHERITS → gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.VehicleAutoStyleEquipProcessor — INHERITS → gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess._adisp_process__hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess._adisp_process__nextWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess._adisp_process__stepCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode.wrappedProcess — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.styled_mode — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:30:35Z | runtime_introspection | Read-only REPL inventory: 244 symbols and 233 relationships.
