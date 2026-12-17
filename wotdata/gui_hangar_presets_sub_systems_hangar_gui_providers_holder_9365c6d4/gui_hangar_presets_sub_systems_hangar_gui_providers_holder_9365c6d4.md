# gui.hangar_presets.sub_systems.hangar_gui_providers_holder runtime API

- Module: gui.hangar_presets.sub_systems.hangar_gui_providers_holder
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:48Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EmptyHangarDynamicGuiProvider", 
    "HangarGuiProvidersHolder", 
    "IHangarGuiController", 
    "IPrbListener", 
    "QUEUE_TYPE", 
    "chain", 
    "collectHangarDynamicGuiProviders", 
    "collectHangarPresetsReaders", 
    "getHangarGuiConfig", 
    "typing"
  ]
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_DEFAULT_BATTLE_MODIFIERS", 
    "_DEFAULT_PRESETS_GETTER", 
    "createAllBonusTypes", 
    "createByPrbEntity", 
    "getBattleModifiers", 
    "getBonusCapsOverrides", 
    "getDefaultBattleModifiers", 
    "getDefaultBonusCapsOverrides", 
    "getDefaultLobbyHeaderHelper", 
    "getDefaultMissionsHelper", 
    "getDefaultPresetsGetter", 
    "getDefaultSuggestedBonusType", 
    "getDefaultVehicleAutoSearchHelper", 
    "getDefaultVehicleMenuHelper", 
    "getDefaultVehiclePlaylistsHelper", 
    "getLobbyHeaderHelper", 
    "getMissionsHelper", 
    "getPresetsGetter", 
    "getSuggestedBonusType", 
    "getVehicleAutoSearchHelper", 
    "getVehicleMenuHelper", 
    "getVehiclePlaylistsHelper"
  ], 
  "bases": [
    "gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider"
  ]
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.createAllBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.createByPrbEntity

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getBattleModifiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getBonusCapsOverrides

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultBattleModifiers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultBonusCapsOverrides

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultLobbyHeaderHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultMissionsHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultPresetsGetter

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultSuggestedBonusType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultVehicleAutoSearchHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultVehicleMenuHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultVehiclePlaylistsHelper

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getLobbyHeaderHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getMissionsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getPresetsGetter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getSuggestedBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getVehicleAutoSearchHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getVehicleMenuHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getVehiclePlaylistsHelper

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/providers/base_dynamic_gui_provider.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder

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

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder", 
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

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder.getBonusGuiProvider

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder", 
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

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder.getCurrentGuiProvider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder", 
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

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder", 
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

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IHangarGuiController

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

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IHangarGuiController.currentGuiProvider

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IHangarGuiController"
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IHangarGuiController.dynamicEconomics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IHangarGuiController"
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IHangarGuiController.sfController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IHangarGuiController"
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener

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

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener"
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener"
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener", 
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

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener", 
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

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.collectHangarDynamicGuiProviders

- Kind: function
- Signature: (config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.collectHangarPresetsReaders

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
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.hangar_presets.sub_systems.hangar_gui_providers_holder.getHangarGuiConfig

- Kind: function
- Signature: (readers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "readers"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/hangar_presets/obsolete/hangar_gui_config.py", 
    "first_line": 25, 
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

- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.createAllBonusTypes (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.createByPrbEntity (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getBattleModifiers (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getBonusCapsOverrides (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultBattleModifiers (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultBonusCapsOverrides (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultVehicleAutoSearchHelper (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getDefaultVehiclePlaylistsHelper (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getLobbyHeaderHelper (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getMissionsHelper (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getPresetsGetter (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getSuggestedBonusType (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getVehicleAutoSearchHelper (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getVehicleMenuHelper (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider.getVehiclePlaylistsHelper (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.EmptyHangarDynamicGuiProvider — INHERITS → gui.hangar_presets.providers.base_dynamic_gui_provider.IHangarDynamicGuiProvider (Runtime class __bases__)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder.fini (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder.getBonusGuiProvider (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder.getCurrentGuiProvider (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder.init (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.HangarGuiProvidersHolder — INHERITS → skeletons.gui.game_control.IHangarGuiProvidersHolder (Runtime class __bases__)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IHangarGuiController — DECLARES_PROPERTY → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IHangarGuiController — DECLARES_PROPERTY → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IHangarGuiController — DECLARES_PROPERTY → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IHangarGuiController.sfController (Runtime property descriptor)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IHangarGuiController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener — DECLARES_METHOD → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener — DECLARES_PROPERTY → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener — DECLARES_PROPERTY → gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener.prbEntity (Runtime property descriptor)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_presets.sub_systems.hangar_gui_providers_holder — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:48Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 38 relationships.
