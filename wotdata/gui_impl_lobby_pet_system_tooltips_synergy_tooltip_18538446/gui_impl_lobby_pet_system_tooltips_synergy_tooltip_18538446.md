# gui.impl.lobby.pet_system.tooltips.synergy_tooltip runtime API

- Module: gui.impl.lobby.pet_system.tooltips.synergy_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:22:54Z
- Symbols: 49
- Resources: 0

## Runtime symbols

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "PetUISettings", 
    "R", 
    "SynergyItem", 
    "SynergyTooltip", 
    "SynergyTooltipModel", 
    "ViewImpl", 
    "ViewSettings"
  ]
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getSetting", 
    "_setSetting", 
    "addSeenPromoPetID", 
    "getLastSeenSynergyLevel", 
    "getSeenInStoragePetIDs", 
    "getSeenPetNameIDs", 
    "getSeenPromoPetIDs", 
    "setLastSeenSynergyLevel", 
    "setSeenInStoragePetIDs", 
    "setSeenPetNameIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings._getSetting

- Kind: method
- Signature: (cls, settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "settingName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings._setSetting

- Kind: method
- Signature: (cls, settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "settingName", 
      "settingValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.addSeenPromoPetID

- Kind: method
- Signature: (cls, seenPetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "seenPetID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getLastSeenSynergyLevel

- Kind: method
- Signature: (cls, petID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getSeenInStoragePetIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getSeenPetNameIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getSeenPromoPetIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.setLastSeenSynergyLevel

- Kind: method
- Signature: (cls, petID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "petID", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.setSeenInStoragePetIDs

- Kind: method
- Signature: (cls, seenPetIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "seenPetIDs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.setSeenPetNameIDs

- Kind: method
- Signature: (cls, seenPetNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "seenPetNames"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/pet_system/pet_ui_settings.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getSynergyLevel", 
    "getSynergyLevels", 
    "getSynergyPoints", 
    "getSynergyProgression", 
    "isFirstClickSynergyAvailable", 
    "isMaxSynergyLevel", 
    "petController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/synergy_helper.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/synergy_helper.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyPoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/synergy_helper.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/synergy_helper.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.isFirstClickSynergyAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/synergy_helper.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.isMaxSynergyLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "petID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/pet_system/synergy_helper.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/tooltips/synergy_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/pet_system/tooltips/synergy_tooltip.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip"
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getProgress", 
    "setProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/tooltips/synergy_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel.getProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/tooltips/synergy_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel.setProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/pet_system/tooltips/synergy_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl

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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl", 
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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl", 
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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl", 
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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl", 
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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl", 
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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl", 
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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl", 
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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl", 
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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl", 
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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl", 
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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl", 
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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl", 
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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl", 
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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl", 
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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings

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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings", 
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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings"
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings"
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings"
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings"
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings._getSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings._setSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.addSeenPromoPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getLastSeenSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getSeenInStoragePetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getSeenPetNameIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getSeenPromoPetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.setLastSeenSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.setSeenInStoragePetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.setSeenPetNameIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyLevels (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyPoints (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyProgression (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.isFirstClickSynergyAvailable (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.isMaxSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel.getProgress (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel.setProgress (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:22:54Z | runtime_introspection | Read-only REPL inventory: 49 symbols and 50 relationships.
