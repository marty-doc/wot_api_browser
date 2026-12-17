# gui.Scaleform.daapi.view.lobby.customization.context.custom_mode runtime API

- Module: gui.Scaleform.daapi.view.lobby.customization.context.custom_mode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:30:32Z
- Symbols: 174
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "Area", 
    "BigWorld", 
    "C11nId", 
    "CamouflageComponent", 
    "CustomMode", 
    "CustomizationMode", 
    "CustomizationsSeller", 
    "DEFAULT_PALETTE", 
    "EMPTY_PERSONAL_NUMBER", 
    "GUI_ITEM_TYPE", 
    "Options", 
    "OutfitApplier", 
    "PersonalNumberComponent", 
    "ProjectionDecalComponent", 
    "SeasonType", 
    "_logger", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "emptyComponent", 
    "fitPersonalNumber", 
    "formatPersonalNumber", 
    "g_currentVehicle", 
    "getAvailableRegions", 
    "getCustomPurchaseItems", 
    "getOutfitWithoutItems", 
    "isItemsQuantityLimitReached", 
    "isNeedToMirrorProjectionDecal", 
    "isPersonalNumberAllowed", 
    "isSlotFilled", 
    "logging", 
    "typing", 
    "wrappedProcess"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.Area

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new C11nId object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new C11nId object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId.areaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId.regionIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId.slotType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CamouflageComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "palette", 
    "patternSize", 
    "toDict"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CamouflageComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CamouflageComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/camouflage.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_CustomMode__SELFINSTALL_ITEM_TYPES", 
    "_CustomMode__configureCamouflageComponent", 
    "_CustomMode__configurePersonalNumberComponent", 
    "_CustomMode__configureProjectionDecalComponent", 
    "_CustomMode__configureProjectionDecalComponentMirror", 
    "_CustomMode__configureProjectionDecalComponentProgression", 
    "_CustomMode__configureProjectionDecalComponentScale", 
    "_CustomMode__getBaseComponent", 
    "_applyItems", 
    "_fillOutfits", 
    "_getComponent", 
    "_getRequestData", 
    "_installItem", 
    "_isOutfitsEmpty", 
    "_isOutfitsModified", 
    "_removeItem", 
    "_selectItem", 
    "_selectSlot", 
    "_sellItem", 
    "_unselectItem", 
    "_unselectSlot", 
    "changeCamouflageColor", 
    "changeCamouflageScale", 
    "changeItemProgression", 
    "changeProjectionDecalScale", 
    "enableEditMode", 
    "getNotModifiedItems", 
    "getPurchaseItems", 
    "installItemToAllSeasons", 
    "installItemToAllTankAreas", 
    "isPossibleToInstallItemForAllSeasons", 
    "isPossibleToInstallToAllTankAreas", 
    "mirrorDecal", 
    "previewItem", 
    "removeItemFromAllSeasons", 
    "removeItemFromAllTankAreas", 
    "removeItemPreview", 
    "removeItems", 
    "storedProgressionLevel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureCamouflageComponent

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configurePersonalNumberComponent

- Kind: method
- Signature: (self, component, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "item"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponent

- Kind: method
- Signature: (self, component, item, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponentMirror

- Kind: method
- Signature: (self, component, item, prevItem, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "component", 
      "item", 
      "prevItem", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponentProgression

- Kind: method
- Signature: (self, component, item, prevItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "component", 
      "item", 
      "prevItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponentScale

- Kind: method
- Signature: (self, component, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__getBaseComponent

- Kind: method
- Signature: (self, item, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._applyItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._fillOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._getComponent

- Kind: method
- Signature: (self, item, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._getRequestData

- Kind: method
- Signature: (self, purchaseItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "purchaseItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._installItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._isOutfitsEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._isOutfitsModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._selectItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._selectSlot

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._sellItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._unselectItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._unselectSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeCamouflageColor

- Kind: method
- Signature: (self, slotId, paletteIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "paletteIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeCamouflageScale

- Kind: method
- Signature: (self, slotId, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeItemProgression

- Kind: method
- Signature: (self, slotId, progression)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "progression"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeProjectionDecalScale

- Kind: method
- Signature: (self, slotId, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "scale"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.enableEditMode

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.getNotModifiedItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.getPurchaseItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.installItemToAllSeasons

- Kind: method
- Signature: (self, slotId, slotData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "slotData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.installItemToAllTankAreas

- Kind: method
- Signature: (self, season, slotType, slotData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "season", 
      "slotType", 
      "slotData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.isPossibleToInstallItemForAllSeasons

- Kind: method
- Signature: (self, slotId, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.isPossibleToInstallToAllTankAreas

- Kind: method
- Signature: (self, intCD, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.mirrorDecal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotId", 
      "option"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.previewItem

- Kind: method
- Signature: (self, intCD, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItemFromAllSeasons

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItemFromAllTankAreas

- Kind: method
- Signature: (self, season, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItemPreview

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItems

- Kind: method
- Signature: (self, onlyCurrent, *intCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyCurrent"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/context/custom_mode.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.storedProgressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._applyItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._cancelChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._configureAttachmentComponent

- Kind: method
- Signature: (self, component, item, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._fillOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._fitOutfits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getAnchorVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getAppliedItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getCommonComponent

- Kind: method
- Signature: (self, item, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getOutfitForSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getRequestData

- Kind: method
- Signature: (self, purchaseItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._installCommonItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._installItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._isOutfitsEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._isOutfitsModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onSpaceDestroy

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._playInstallEffect

- Kind: method
- Signature: (self, item, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._removeCommonItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._removeHiddenFromOutfit

- Kind: method
- Signature: (self, outfit, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._selectCommonItem

- Kind: method
- Signature: (self, intCD, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._selectItem

- Kind: method
- Signature: (self, intCD, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._selectSlot

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._sellItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._unselectItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._unselectSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._validateItem

- Kind: method
- Signature: (self, item, slotId, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.applyItems

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.cancelChanges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.changeAttachmentScale

- Kind: method
- Signature: (self, slotId, scaleFactorId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.changeTab

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.currentOutfit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getAnchorParams

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getAnchorVOs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getAppliedItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getComponentFromSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getDependenciesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getItemAppliedCount

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getItemFromSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getItemInventoryCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getModifiedOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getModifiedOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOriginalOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOriginalOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOutfitsInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOutfitsLockedItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getPurchaseLimit

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getSlotDataFromSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.installItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isOutfitsEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isOutfitsHasLockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isOutfitsModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isRegion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.onVehicleChangeStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.originalOutfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.prevTabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.removeFromSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.removeItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.removeItemsFromSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.returnToPreviousTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.rotateAttachment

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.season

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectSlot

- Kind: method
- Signature: (self, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectedItem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectedSlot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.sellItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.slotType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.tabId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.unselectItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.unselectSlot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.updateOutfits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._getTotalPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.DEFAULT_PALETTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.EMPTY_PERSONAL_NUMBER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.Options

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMBO_MIRRORED", 
    "MIRRORED_HORIZONTALLY", 
    "MIRRORED_VERTICALLY", 
    "NONE", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS", 
    "PROJECTION_DECALS_ALLOWED_OPTIONS_VALUE", 
    "RANGE"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "appliedTo", 
    "customType", 
    "fields", 
    "id", 
    "isFilled", 
    "number", 
    "toDict"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/personal_number.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/personal_number.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "customType", 
    "doubleSided", 
    "fields", 
    "id", 
    "isFilled", 
    "isMirroredHorizontally", 
    "isMirroredVertically", 
    "matchingTag", 
    "options", 
    "position", 
    "preview", 
    "progressionLevel", 
    "rotation", 
    "scale", 
    "scaleFactorId", 
    "showOn", 
    "slotId", 
    "tags", 
    "tintColor"
  ], 
  "bases": [
    "serialization.serializable_component.SerializableComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.isFilled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/projection_decal.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.isMirroredHorizontally

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/projection_decal.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.isMirroredVertically

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/serializable_types/customizations/projection_decal.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.matchingTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent"
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.SeasonType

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.SeasonType.fromArenaKind

- Kind: method
- Signature: (arenaKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.SeasonType", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode._logger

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.adisp_async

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.adisp_process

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.emptyComponent

- Kind: function
- Signature: (itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/containers.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.fitPersonalNumber

- Kind: function
- Signature: (number, digitsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "number", 
      "digitsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 578, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.formatPersonalNumber

- Kind: function
- Signature: (number, digitsCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "number", 
      "digitsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.g_currentVehicle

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.getAvailableRegions

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "areaId", 
      "slotType", 
      "vehicleDescr", 
      "vehicleOutfit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/customization/shared.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.getCustomPurchaseItems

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.getOutfitWithoutItems

- Kind: function
- Signature: (outfitsInfo, intCD, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "outfitsInfo", 
      "intCD", 
      "count"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.isItemsQuantityLimitReached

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.isNeedToMirrorProjectionDecal

- Kind: function
- Signature: (item, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/__init__.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.isPersonalNumberAllowed

- Kind: function
- Signature: (personalNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "personalNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/c11n_components.py", 
    "first_line": 1824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.isSlotFilled

- Kind: function
- Signature: (outfit, slotId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "outfit", 
      "slotId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/customization/shared.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess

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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess._adisp_process__hideWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess._adisp_process__nextWaiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess", 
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

### gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess._adisp_process__stepCallback

- Kind: method
- Signature: (self, isStop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess", 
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

- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.Area — INHERITS → vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.C11nId — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CamouflageComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CamouflageComponent.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CamouflageComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureCamouflageComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configurePersonalNumberComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponentMirror (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponentProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__configureProjectionDecalComponentScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._CustomMode__getBaseComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._fillOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._getComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._getRequestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode._unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeCamouflageColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeCamouflageScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeItemProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.changeProjectionDecalScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.enableEditMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.getNotModifiedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.getPurchaseItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.installItemToAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.installItemToAllTankAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.isPossibleToInstallItemForAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.isPossibleToInstallToAllTankAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.mirrorDecal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.previewItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItemFromAllSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItemFromAllTankAreas (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItemPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.removeItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode.storedProgressionLevel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomMode — INHERITS → gui.Scaleform.daapi.view.lobby.customization.context.customization_mode.CustomizationMode (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._configureAttachmentComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._fillOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._fitOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getCommonComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getOutfitForSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._getRequestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._installCommonItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onSpaceDestroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onStop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._playInstallEffect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._removeCommonItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._removeHiddenFromOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._selectCommonItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._validateItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.applyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.cancelChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.changeAttachmentScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.changeTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getAnchorVOs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getAppliedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getComponentFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getDependenciesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getItemAppliedCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getItemFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getItemInventoryCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getModifiedOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getModifiedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOriginalOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOriginalOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOutfitsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getOutfitsLockedItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getPurchaseLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.getSlotDataFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.installItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isOutfitsEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isOutfitsHasLockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isOutfitsModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.removeFromSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.removeItemsFromSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.returnToPreviousTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.rotateAttachment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.unselectItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.unselectSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.updateOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode._events (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.currentOutfit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.isRegion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.originalOutfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.prevTabId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.season (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectedItem (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.selectedSlot (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.source (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.tabId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode.tabs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationMode — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._getMsgCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._getTotalPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.CustomizationsSeller — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.OutfitApplier — INHERITS → gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent.isFilled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.PersonalNumberComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.isFilled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.isMirroredHorizontally (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.isMirroredVertically (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent.matchingTag (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.ProjectionDecalComponent — INHERITS → serialization.serializable_component.SerializableComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.SeasonType — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.SeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess._adisp_process__hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess._adisp_process__nextWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess._adisp_process__stepCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode.wrappedProcess — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.context.custom_mode — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:30:32Z | runtime_introspection | Read-only REPL inventory: 174 symbols and 161 relationships.
