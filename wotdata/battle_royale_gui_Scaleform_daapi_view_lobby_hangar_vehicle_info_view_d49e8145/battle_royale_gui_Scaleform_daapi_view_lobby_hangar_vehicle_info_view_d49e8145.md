# battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view runtime API

- Module: battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:20Z
- Symbols: 110
- Resources: 0

## Runtime symbols

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BATTLE_ROYALE_VEHICLE_INFO_SOUND_SPACE", 
    "BattleRoyaleVehicleInfoMeta", 
    "CachedBlur", 
    "CommandMapping", 
    "FUNCTIONAL_FLAG", 
    "HangarVehicleInfo", 
    "HangarVehicleModulesConfigurator", 
    "IBattleRoyaleController", 
    "IGlobalListener", 
    "IItemsCache", 
    "R", 
    "VehicleModulesConfiguratorCmp", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "br_helpers", 
    "dependency", 
    "g_currentVehicle", 
    "getTypeBigIconPath", 
    "logging", 
    "text_styles"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BATTLE_ROYALE_VEHICLE_INFO_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setDataS", 
    "onClose"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleRoyaleVehicleInfoMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/BattleRoyaleVehicleInfoMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur._CachedBlur__updateRects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.addRect

- Kind: method
- Signature: (self, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.changeRect

- Kind: method
- Signature: (self, rectId, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rectId", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.removeRect

- Kind: method
- Signature: (self, rectId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rectId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_HangarVehicleInfo__battleRoyaleController", 
    "_HangarVehicleInfo__itemsCache", 
    "_HangarVehicleInfo__onBattleRoyaleEnabledChanged", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "getSelectedVehicle", 
    "onClose", 
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BattleRoyaleVehicleInfoMeta.BattleRoyaleVehicleInfoMeta", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._HangarVehicleInfo__onBattleRoyaleEnabledChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_HangarVehicleModulesConfigurator__INITIAL_LEVEL", 
    "_HangarVehicleModulesConfigurator__itemsCache", 
    "_canBeShown", 
    "_getHighlightedModules", 
    "_getItem", 
    "_isModuleSelected", 
    "_recreate", 
    "_setCurrentLevel", 
    "_syncVehicle", 
    "_updateColumns", 
    "getAvailableLevel", 
    "setAvailableLevel", 
    "setVehicle"
  ], 
  "bases": [
    "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._canBeShown

- Kind: method
- Signature: (self, intCD, level, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "level", 
      "unlocks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._getHighlightedModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._getItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._isModuleSelected

- Kind: method
- Signature: (self, item, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._recreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._setCurrentLevel

- Kind: method
- Signature: (self, moduleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "moduleLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._syncVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._updateColumns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator.getAvailableLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator.setAvailableLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/lobby/hangar_vehicle_info_view.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "place"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isModeSelector"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selectedSubModeID"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subModeID", 
      "updateNeeded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctx", 
      "parent", 
      "guiLoader"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_canBeShown", 
    "_dispose", 
    "_getHighlightedModules", 
    "_getItem", 
    "_init", 
    "_installModule", 
    "_isModuleSelected", 
    "_mayInstallModuleOnCurrentVehicle", 
    "_recreate", 
    "_refresh", 
    "_sendUpdate", 
    "_setCurrentLevel", 
    "_syncVehicle", 
    "_updateColumns", 
    "_updateLinks", 
    "getAvailableLevel", 
    "onClick", 
    "setAvailableLevel", 
    "setVehicle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehModulesConfiguratorCmpMeta.VehModulesConfiguratorCmpMeta"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._canBeShown

- Kind: method
- Signature: (self, intCD, level, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "level", 
      "unlocks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._getHighlightedModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._getItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._installModule

- Kind: method
- Signature: (self, moduleItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "moduleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._isModuleSelected

- Kind: method
- Signature: (self, item, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._mayInstallModuleOnCurrentVehicle

- Kind: method
- Signature: (self, mItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._recreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._sendUpdate

- Kind: method
- Signature: (self, updatedIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updatedIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._setCurrentLevel

- Kind: method
- Signature: (self, moduleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "moduleLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._syncVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._updateColumns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._updateLinks

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.getAvailableLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.onClick

- Kind: method
- Signature: (self, intCD, columnIdx, moduleIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "columnIdx", 
      "moduleIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.setAvailableLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.g_currentVehicle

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

### battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.getTypeBigIconPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "isElite"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3044, 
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

- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta.as_setDataS (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta.onClose (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.BattleRoyaleVehicleInfoMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.addRect (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.changeRect (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.disable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.enable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.fini (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.removeRect (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur — DECLARES_PROPERTY → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.config (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur — DECLARES_PROPERTY → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur.enabled (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.CachedBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.FUNCTIONAL_FLAG — INHERITS → shared_utils.BitmaskHelper (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._HangarVehicleInfo__onBattleRoyaleEnabledChanged (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._dispose (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._onRegisterFlashComponent (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo._populate (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.getSelectedVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.onClose (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo.onPrbEntitySwitching (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo — INHERITS → gui.Scaleform.daapi.view.meta.BattleRoyaleVehicleInfoMeta.BattleRoyaleVehicleInfoMeta (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleInfo — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._canBeShown (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._getHighlightedModules (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._getItem (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._isModuleSelected (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._recreate (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._setCurrentLevel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._syncVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator._updateColumns (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator.getAvailableLevel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator.setAvailableLevel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator.setVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.HangarVehicleModulesConfigurator — INHERITS → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.startGlobalListening (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.fini (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.init (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.onDisconnected (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.update (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.items (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._canBeShown (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._dispose (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._getHighlightedModules (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._getItem (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._init (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._installModule (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._isModuleSelected (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._mayInstallModuleOnCurrentVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._recreate (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._refresh (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._sendUpdate (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._setCurrentLevel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._syncVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._updateColumns (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp._updateLinks (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.getAvailableLevel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.onClick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.setAvailableLevel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp.setVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view.VehicleModulesConfiguratorCmp — INHERITS → gui.Scaleform.daapi.view.meta.VehModulesConfiguratorCmpMeta.VehModulesConfiguratorCmpMeta (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view — IMPORTS → CommandMapping (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view — IMPORTS → gui.Scaleform.daapi.view.common.battle_royale.br_helpers (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:20Z | runtime_introspection | Read-only REPL inventory: 110 symbols and 120 relationships.
