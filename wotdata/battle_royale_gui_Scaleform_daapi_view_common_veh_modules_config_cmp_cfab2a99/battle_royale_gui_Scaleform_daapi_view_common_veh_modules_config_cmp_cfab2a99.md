# battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp runtime API

- Module: battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:12Z
- Symbols: 38
- Resources: 0

## Runtime symbols

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "R", 
    "VehModulesConfiguratorCmpMeta", 
    "VehicleModulesConfiguratorCmp", 
    "_GAP_BETWEEN_COLUMNS", 
    "_GAP_BETWEEN_MODULES", 
    "_ITEM_TYPE_TO_HEADER_ICON", 
    "_getHeaderIcon", 
    "_logger", 
    "_makeColumnVO", 
    "_makeFirstColumnVO", 
    "_makeItemVO", 
    "_makeModuleVO", 
    "absolute_import", 
    "backport", 
    "getTreeModuleIcon", 
    "int2roman", 
    "isItemVehicleHull", 
    "logging", 
    "lrange", 
    "typing"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.GUI_ITEM_TYPE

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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehModulesConfiguratorCmpMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setItemsS", 
    "as_updateItemsS", 
    "onClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehModulesConfiguratorCmpMeta.as_setItemsS

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehModulesConfiguratorCmpMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehModulesConfiguratorCmpMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehModulesConfiguratorCmpMeta.as_updateItemsS

- Kind: method
- Signature: (self, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehModulesConfiguratorCmpMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "items"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehModulesConfiguratorCmpMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehModulesConfiguratorCmpMeta.onClick

- Kind: method
- Signature: (self, intCD, columnIdx, moduleIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehModulesConfiguratorCmpMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "columnIdx", 
      "moduleIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehModulesConfiguratorCmpMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp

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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._canBeShown

- Kind: method
- Signature: (self, intCD, level, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._getHighlightedModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._getItem

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._installModule

- Kind: method
- Signature: (self, moduleItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._isModuleSelected

- Kind: method
- Signature: (self, item, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._mayInstallModuleOnCurrentVehicle

- Kind: method
- Signature: (self, mItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._recreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._refresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._sendUpdate

- Kind: method
- Signature: (self, updatedIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._setCurrentLevel

- Kind: method
- Signature: (self, moduleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._syncVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._updateColumns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._updateLinks

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp.getAvailableLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp.onClick

- Kind: method
- Signature: (self, intCD, columnIdx, moduleIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp.setAvailableLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp", 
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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp._GAP_BETWEEN_COLUMNS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp._GAP_BETWEEN_MODULES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp._getHeaderIcon

- Kind: function
- Signature: (item, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp._logger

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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp._makeColumnVO

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "index", 
      "modules", 
      "headerIcon", 
      "selected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp._makeFirstColumnVO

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
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp._makeItemVO

- Kind: function
- Signature: (intCD, icon, selected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "intCD", 
      "icon", 
      "selected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp._makeModuleVO

- Kind: function
- Signature: (item, selected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "selected"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/Scaleform/daapi/view/common/veh_modules_config_cmp.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.getTreeModuleIcon

- Kind: function
- Signature: (vModule)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vModule"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/battle_royale_settings_loader.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.isItemVehicleHull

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

### battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.lrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

range(stop) -> list of integers
range(start, stop[, step]) -> list of integers

Return a list containing an arithmetic progression of integers.
range(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.
When step is given, it specifies the increment (or decrement).
For example, range(4) returns [0, 1, 2, 3].  The end point is omitted!
These are exactly the valid indices for a list of 4 elements.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "range(stop) -> list of integers\nrange(start, stop[, step]) -> list of integers\n\nReturn a list containing an arithmetic progression of integers.\nrange(i, j) returns [i, i+1, i+2, ..., j-1]; start (!) defaults to 0.\nWhen step is given, it specifies the increment (or decrement).\nFor example, range(4) returns [0, 1, 2, 3].  The end point is omitted!\nThese are exactly the valid indices for a list of 4 elements.", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehModulesConfiguratorCmpMeta — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehModulesConfiguratorCmpMeta.as_setItemsS (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehModulesConfiguratorCmpMeta — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehModulesConfiguratorCmpMeta.as_updateItemsS (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehModulesConfiguratorCmpMeta — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehModulesConfiguratorCmpMeta.onClick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehModulesConfiguratorCmpMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._canBeShown (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._dispose (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._getHighlightedModules (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._getItem (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._init (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._installModule (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._isModuleSelected (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._mayInstallModuleOnCurrentVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._recreate (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._refresh (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._sendUpdate (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._setCurrentLevel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._syncVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._updateColumns (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp._updateLinks (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp.getAvailableLevel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp.onClick (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp.setAvailableLevel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp.setVehicle (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp.VehicleModulesConfiguratorCmp — INHERITS → gui.Scaleform.daapi.view.meta.VehModulesConfiguratorCmpMeta.VehModulesConfiguratorCmpMeta (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp — IMPORTS → logging (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.common.veh_modules_config_cmp — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:12Z | runtime_introspection | Read-only REPL inventory: 38 symbols and 29 relationships.
