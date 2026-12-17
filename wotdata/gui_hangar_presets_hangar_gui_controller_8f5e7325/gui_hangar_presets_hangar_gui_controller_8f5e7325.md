# gui.hangar_presets.hangar_gui_controller runtime API

- Module: gui.hangar_presets.hangar_gui_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:42Z
- Symbols: 40
- Resources: 0

## Runtime symbols

### gui.hangar_presets.hangar_gui_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HangarGuiController", 
    "HangarGuiDynamicEconomics", 
    "HangarGuiProvidersHolder", 
    "HangarGuiScaleformController", 
    "IHangarGuiController", 
    "IPrbListener", 
    "typing"
  ]
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_HangarGuiController__getSubSystems", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "fini", 
    "init", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IHangarGuiController", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiController._HangarGuiController__getSubSystems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/hangar_gui_controller.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiController"
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiController"
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/hangar_gui_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/hangar_gui_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiController"
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HangarGuiDynamicEconomics__checkBonusCaps", 
    "_HangarGuiDynamicEconomics__checkCrystalRewards", 
    "_HangarGuiDynamicEconomics__lobbyContext", 
    "checkBonusCaps", 
    "checkCrystalRewards", 
    "checkCurrentBonusCaps", 
    "checkCurrentCrystalRewards", 
    "fini"
  ], 
  "bases": [
    "skeletons.gui.game_control.IHangarGuiDynamicEconomics"
  ]
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics._HangarGuiDynamicEconomics__checkBonusCaps

- Kind: method
- Signature: (self, bonusType, bonusCaps, guiProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "bonusType", 
      "bonusCaps", 
      "guiProvider"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_dynamic_economics.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics._HangarGuiDynamicEconomics__checkCrystalRewards

- Kind: method
- Signature: (self, bonusType, guiProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusType", 
      "guiProvider"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_dynamic_economics.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkBonusCaps

- Kind: method
- Signature: (self, bonusType, bonusCaps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusType", 
      "bonusCaps"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_dynamic_economics.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkCrystalRewards

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_dynamic_economics.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkCurrentBonusCaps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonusCaps", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_dynamic_economics.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkCurrentCrystalRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_dynamic_economics.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_dynamic_economics.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EMPTY_GUI_PROVIDER", 
    "fini", 
    "getBonusGuiProvider", 
    "getCurrentGuiProvider", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.game_control.IHangarGuiProvidersHolder", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_providers_holder.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.getBonusGuiProvider

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_providers_holder.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.getCurrentGuiProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "defaultQueueType"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_providers_holder.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/sub_systems/hangar_gui_providers_holder.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_HangarGuiScaleformController__getChangeableComponents", 
    "currentPresetGetter", 
    "fini", 
    "getCurrentPreset", 
    "holdHangar", 
    "isComponentAvailable", 
    "releaseHangar", 
    "updateChangeableComponents", 
    "updateComponentsVisibility"
  ], 
  "bases": [
    "skeletons.gui.game_control.IHangarGuiScaleformController"
  ]
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController._HangarGuiScaleformController__getChangeableComponents

- Kind: method
- Signature: (hangarGuiSfCtrl, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hangarGuiSfCtrl"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_helpers.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.currentPresetGetter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController"
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_sf_controller.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.getCurrentPreset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_sf_controller.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.holdHangar

- Kind: method
- Signature: (self, hangar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hangar"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_sf_controller.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.isComponentAvailable

- Kind: method
- Signature: (hangarGuiSfCtrl, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hangarGuiSfCtrl"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_helpers.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.releaseHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_sf_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.updateChangeableComponents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isVisible", 
      "force"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_sf_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.updateComponentsVisibility

- Kind: method
- Signature: (hangarGuiSfCtrl, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hangarGuiSfCtrl"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_helpers.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.hangar_presets.hangar_gui_controller.IHangarGuiController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.hangar_presets.hangar_gui_controller.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IHangarGuiController"
}

### gui.hangar_presets.hangar_gui_controller.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IHangarGuiController"
}

### gui.hangar_presets.hangar_gui_controller.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IHangarGuiController"
}

### gui.hangar_presets.hangar_gui_controller.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_presets.hangar_gui_controller.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IPrbListener"
}

### gui.hangar_presets.hangar_gui_controller.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IPrbListener"
}

### gui.hangar_presets.hangar_gui_controller.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.hangar_gui_controller.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.hangar_gui_controller.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 23, 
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

- gui.hangar_presets.hangar_gui_controller.HangarGuiController — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiController._HangarGuiController__getSubSystems (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiController — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiController.fini (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiController — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiController.init (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiController — DECLARES_PROPERTY → gui.hangar_presets.hangar_gui_controller.HangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.HangarGuiController — DECLARES_PROPERTY → gui.hangar_presets.hangar_gui_controller.HangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.HangarGuiController — DECLARES_PROPERTY → gui.hangar_presets.hangar_gui_controller.HangarGuiController.sfController (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.HangarGuiController — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller.HangarGuiController — INHERITS → skeletons.gui.game_control.IHangarGuiController (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics._HangarGuiDynamicEconomics__checkBonusCaps (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics._HangarGuiDynamicEconomics__checkCrystalRewards (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkBonusCaps (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkCrystalRewards (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkCurrentBonusCaps (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.checkCurrentCrystalRewards (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics.fini (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiDynamicEconomics — INHERITS → skeletons.gui.game_control.IHangarGuiDynamicEconomics (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.fini (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.getBonusGuiProvider (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.getCurrentGuiProvider (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder.init (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller.HangarGuiProvidersHolder — INHERITS → skeletons.gui.game_control.IHangarGuiProvidersHolder (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController._HangarGuiScaleformController__getChangeableComponents (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.fini (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.getCurrentPreset (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.holdHangar (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.isComponentAvailable (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.releaseHangar (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.updateChangeableComponents (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.updateComponentsVisibility (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController — DECLARES_PROPERTY → gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController.currentPresetGetter (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.HangarGuiScaleformController — INHERITS → skeletons.gui.game_control.IHangarGuiScaleformController (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller.IHangarGuiController — DECLARES_PROPERTY → gui.hangar_presets.hangar_gui_controller.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.IHangarGuiController — DECLARES_PROPERTY → gui.hangar_presets.hangar_gui_controller.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.IHangarGuiController — DECLARES_PROPERTY → gui.hangar_presets.hangar_gui_controller.IHangarGuiController.sfController (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller.IPrbListener — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.IPrbListener — DECLARES_METHOD → gui.hangar_presets.hangar_gui_controller.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.hangar_presets.hangar_gui_controller.IPrbListener — DECLARES_PROPERTY → gui.hangar_presets.hangar_gui_controller.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.IPrbListener — DECLARES_PROPERTY → gui.hangar_presets.hangar_gui_controller.IPrbListener.prbEntity (Runtime property descriptor)
- gui.hangar_presets.hangar_gui_controller.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_presets.hangar_gui_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:42Z | runtime_introspection | Read-only REPL inventory: 40 symbols and 42 relationships.
