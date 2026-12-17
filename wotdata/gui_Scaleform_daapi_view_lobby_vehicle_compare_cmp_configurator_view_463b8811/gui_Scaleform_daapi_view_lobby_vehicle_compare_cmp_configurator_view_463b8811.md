# gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:36:21Z
- Symbols: 526
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "CREW_SOUND_OVERLAY_SPACE", 
    "CompareInteractingItem", 
    "CrewSkillsManager", 
    "CrewTypes", 
    "EVENT_BUS_SCOPE", 
    "FITTING_MODULES", 
    "FittingSlotVO", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "IGuiLoader", 
    "IItemsCache", 
    "IVehicleComparisonBasket", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "LoadViewEvent", 
    "LobbySubView", 
    "ModuleProcessor", 
    "R", 
    "REQ_CRITERIA", 
    "SFViewLoadParams", 
    "TOOLTIPS_CONSTANTS", 
    "VEHICLE_COMPARE_CONSTANTS", 
    "VEHICLE_FITTING_SLOTS", 
    "VEH_COMPARE", 
    "VIEW_ALIAS", 
    "Vehicle", 
    "VehicleCompareConfiguratorBaseView", 
    "VehicleCompareConfiguratorMain", 
    "VehicleCompareConfiguratorMainMeta", 
    "VehicleCompareConfiguratorView", 
    "VehicleCompareConfiguratorViewMeta", 
    "VehicleCompareParameters", 
    "VehicleState", 
    "_CmpOptDeviceRemover", 
    "_ConfigFittingSlotVO", 
    "_EMPTY_ID", 
    "_SLOT_DATA_INDEXES", 
    "_getSlotDataIndexes", 
    "_getVehicleModulesBySlotType", 
    "_ms", 
    "absolute_import", 
    "adisp_process", 
    "cmp_helpers", 
    "deepcopy", 
    "dependency", 
    "findFirst", 
    "g_cmpConfiguratorVehicle", 
    "getFittingSlotsData", 
    "iteritems", 
    "itervalues", 
    "pushMessagesFromResult", 
    "typing", 
    "vehicle_adjusters", 
    "vehicles"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CREW_SOUND_OVERLAY_SPACE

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
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CompareInteractingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "clear", 
    "onSelected"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.InteractingItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CompareInteractingItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CompareInteractingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_compare/interactors.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_applyTankmanSkill", 
    "changeCrewSkillLevel", 
    "dispose", 
    "getCrewSkillLevel", 
    "getSelectedSkills", 
    "getVehicle", 
    "recalculateCrewBonuses", 
    "updateSkills"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager._applyTankmanSkill

- Kind: method
- Signature: (cls, vehicle, tankmenToUpdate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "vehicle", 
      "tankmenToUpdate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.changeCrewSkillLevel

- Kind: method
- Signature: (self, newSkillsLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newSkillsLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.getCrewSkillLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.getSelectedSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.recalculateCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.updateSkills

- Kind: method
- Signature: (self, skillsByTankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillsByTankman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "CREW_AVAILABLE_SKILLS", 
    "CURRENT", 
    "SKILL_100", 
    "SKILL_50", 
    "SKILL_75"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.FittingSlotVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_prepareModule"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.FittingSlotVO._prepareModule

- Kind: method
- Signature: (self, modulesData, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.FittingSlotVO", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modulesData", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/fitting_slot_vo.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCompactDesr", 
      "initParameters"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "index", 
      "vehicle", 
      "crewLvl", 
      "crewSkills", 
      "selectedShellIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1012, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1015, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "getter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 996, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1024, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LoadViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events._ViewEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LobbySubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LobbySubView.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LobbySubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/__init__.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT_PREFIX", 
    "ITEMS_MSG_PREFIXES", 
    "_errorHandler", 
    "_formMessage", 
    "_getMsgCtx"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.ItemProcessor"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor", 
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
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor._formMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/processors/module.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEHICLE_COMPARE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "VEHICLE_CMP_ADD_VEHICLE_POPOVER", 
    "VEHICLE_COMPARE_CART_POPOVER", 
    "VEHICLE_COMPARE_PARAMS", 
    "VEHICLE_CONFIGURATOR_EQUIPMENT_WIDGET", 
    "VEHICLE_CONFIGURATOR_MODIFICATIONS_WIDGET", 
    "VEHICLE_CONFIGURATOR_PARAM_RENDERER_LINKAGE", 
    "VEHICLE_CONFIGURATOR_SKILLS_WIDGET", 
    "VEHICLE_CONFIGURATOR_VIEW", 
    "VEHICLE_CONFIGURATOR_VIEW_LINKAGE", 
    "VEHICLE_MODULES_VIEW", 
    "VEHICLE_MODULES_VIEW_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEH_COMPARE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 188, 
  "attribute_names": [
    "ADDVEHPOPOVER_BTNADD", 
    "ADDVEHPOPOVER_BTNCANCEL", 
    "ADDVEHPOPOVER_HEADER", 
    "ADDVEHPOPOVER_SHOWONLYMYVAHICLES", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE_HEADER", 
    "ADDVEHPOPOVER_VEHICLENAME", 
    "CARTPOPOVER_CONFIGURATIONTYPE_BASIC", 
    "CARTPOPOVER_CONFIGURATIONTYPE_CURRENT", 
    "CARTPOPOVER_CONFIGURATIONTYPE_CUSTOM", 
    "CARTPOPOVER_CONFIGURATIONTYPE_ENUM", 
    "CARTPOPOVER_CONFIGURATIONTYPE_PREMIUM", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP_ATTENTION", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_GOTOCOMPAREBTN_LABEL", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEALLBTN_LABEL", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_SORTING_NATION", 
    "CARTPOPOVER_SORTING_NATION_BODY", 
    "CARTPOPOVER_SORTING_NATION_HEADER", 
    "CARTPOPOVER_SORTING_VEHLVL", 
    "CARTPOPOVER_SORTING_VEHLVL_BODY", 
    "CARTPOPOVER_SORTING_VEHLVL_HEADER", 
    "CARTPOPOVER_SORTING_VEHNAME", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP_BODY", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP_HEADER", 
    "CARTPOPOVER_SORTING_VEHTYPE", 
    "CARTPOPOVER_SORTING_VEHTYPE_BODY", 
    "CARTPOPOVER_SORTING_VEHTYPE_HEADER", 
    "CARTPOPOVER_TITLE", 
    "COMPAREVEHICLEBTN_TOOLTIPS_DISABLEDONSERVER_ATTENTION", 
    "HEADER_CLOSEBTN_LABEL", 
    "MENU_CLONEFORCOMPARE", 
    "MODULESVIEW_CLOSEBTNLABEL", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_COMPAREBTNLABEL", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_RESETBTNLABEL", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_TITLE", 
    "MODULESVIEW_VEHICLESTATUS_INHANGAR", 
    "MODULESVIEW_VEHICLESTATUS_READYTOBUY", 
    "MODULESVIEW_VEHICLESTATUS_READYTORESEARCH", 
    "SKILLSCONF_EMPTY", 
    "SKILLSCONF_EMPTYTOOLTIP_BODY", 
    "SKILLSCONF_EMPTYTOOLTIP_HEADER", 
    "SKILLSCONF_HEADER", 
    "SKILLSELECT_BONUSSKILLS", 
    "SKILLSELECT_BUTTON_ADDTOCOMPARE", 
    "SKILLSELECT_BUTTON_CANCEL", 
    "SKILLSELECT_BUTTON_RESTORE", 
    "SKILLSELECT_MAJORSKILLS", 
    "SKILLSELECT_TOOLTIPHINT", 
    "SKILLSELECT_TOOLTIP_ADDITIONALROLES", 
    "SKILLSELECT_TOOLTIP_GENERALPRINCIPLE", 
    "SKILLSELECT_TOOLTIP_GENERALPRINCIPLEDESCRIPTION", 
    "SKILLSELECT_TOOLTIP_HEADING", 
    "SKILLSELECT_TOOLTIP_ROLES", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_HEADER", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_HEADER", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "VEHCONF_APPLYBTNLABEL", 
    "VEHCONF_BTNCLEANUP", 
    "VEHCONF_CANCELBTNLABEL", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_CONFAVAILABLE", 
    "VEHCONF_DOESNTAFFECT", 
    "VEHCONF_EQUIPMENT", 
    "VEHCONF_HEADER", 
    "VEHCONF_MODIFICATIONS_CHOOSE", 
    "VEHCONF_MODIFICATIONS_TITLE", 
    "VEHCONF_MODULES", 
    "VEHCONF_RESETBTNLABEL", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP_BODY", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP_HEADER", 
    "VEHCONF_TOOLTIPS_CAMOINFO", 
    "VEHCONF_TOOLTIPS_CAMOINFODISABLED_BODY", 
    "VEHCONF_TOOLTIPS_CAMOINFODISABLED_HEADER", 
    "VEHCONF_TOOLTIPS_CAMOTITLE", 
    "VEHCONF_TOOLTIPS_DEFCAMOINFO", 
    "VEHCONF_TOOLTIPS_DEVICENOTAFFECTEDTTC", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_DESCRIPTION", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_REMOVE", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_TITLE", 
    "VEHCONF_TOOLTIPS_REVERTBTN_BODY", 
    "VEHCONF_TOOLTIPS_REVERTBTN_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESLABEL_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESLABEL_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESOFF_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESOFF_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESON_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESON_HEADER", 
    "VEHCONF_TOPMODULESBTNLABEL", 
    "VEHCONF_TOPMODULESLABEL", 
    "VEHICLECOMPAREVIEW_BTNADDVEHICLES", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_BASIC", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_CURRENT", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_CUSTOM", 
    "VEHICLECOMPAREVIEW_CONFIGURE", 
    "VEHICLECOMPAREVIEW_TOHANGAR", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_ADDVEHICLES_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_ADDVEHICLES_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_CONFIGURE_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_CONFIGURE_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEALLVEHICLES_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEALLVEHICLES_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEFROMCOMPARE_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEFROMCOMPARE_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOHANGAR_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOHANGAR_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOPREVIEW_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOPREVIEW_HEADER", 
    "VEHICLECOMPAREVIEW_TOPPANEL_NOVEHICLE", 
    "VEHICLECOMPAREVIEW_TOPPANEL_PREMIUM", 
    "VEHICLECOMPAREVIEW_TOPPANEL_VEHICLESCOUNT", 
    "VEHICLECOMPAREVIEW_TOPREVIEW", 
    "VEHPREVIEW_COMPAREINFO_ADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE", 
    "VEH

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEH_COMPARE.cartpopover_configurationtype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEH_COMPARE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/VEH_COMPARE.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_VehicleCompareConfiguratorBaseView__tryToInit", 
    "_dispose", 
    "_init", 
    "_populate", 
    "onBasketParametersChanged", 
    "onBattleBoosterUpdated", 
    "onCamouflageUpdated", 
    "onCrewLevelUpdated", 
    "onCrewSkillUpdated", 
    "onEquipmentUpdated", 
    "onModulesUpdated", 
    "onOptDeviceUpdated", 
    "onPostProgressionUpdated", 
    "onResetToDefault", 
    "onShellsUpdated", 
    "onShow", 
    "setContainer"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorBaseViewMeta.VehicleCompareConfiguratorBaseViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView._VehicleCompareConfiguratorBaseView__tryToInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView._init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onBasketParametersChanged

- Kind: method
- Signature: (self, basketVehData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "basketVehData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onBattleBoosterUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onCamouflageUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onCrewLevelUpdated

- Kind: method
- Signature: (self, newLvl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newLvl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onCrewSkillUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onEquipmentUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onModulesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onOptDeviceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onPostProgressionUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onResetToDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onShellsUpdated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateShells", 
      "selectedIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "-1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.setContainer

- Kind: method
- Signature: (self, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_base.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_VehicleCompareConfiguratorMain__canClose", 
    "_VehicleCompareConfiguratorMain__checkAndRemoveIncompatibleEquipments", 
    "_VehicleCompareConfiguratorMain__getStockModules", 
    "_VehicleCompareConfiguratorMain__getTopModules", 
    "_VehicleCompareConfiguratorMain__installBattleBooster", 
    "_VehicleCompareConfiguratorMain__installEquipment", 
    "_VehicleCompareConfiguratorMain__installPostProgression", 
    "_VehicleCompareConfiguratorMain__isHasDifferences", 
    "_VehicleCompareConfiguratorMain__launchOptDeviceRemoving", 
    "_VehicleCompareConfiguratorMain__notifyViews", 
    "_VehicleCompareConfiguratorMain__onBasketParametersChanged", 
    "_VehicleCompareConfiguratorMain__onBasketStateChanged", 
    "_VehicleCompareConfiguratorMain__recalculateCrewBonuses", 
    "_VehicleCompareConfiguratorMain__updateSelectedShell", 
    "_dispose", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "applyNewParameters", 
    "as_showViewS", 
    "changeDynRoleSlot", 
    "closeView", 
    "comparisonBasket", 
    "getBasketVehCmpData", 
    "getCrewSkillsManager", 
    "getCurrentCrewSkillLevel", 
    "getCurrentCrewSkills", 
    "getCurrentShellIndex", 
    "getCurrentVehicle", 
    "getCurrentVehicleCopy", 
    "getCurrentVehicleItem", 
    "getInitialVehicleData", 
    "installBattleBooster", 
    "installEquipment", 
    "installOptionalDevice", 
    "installPostProgression", 
    "isCamouflageSet", 
    "isCurrentVehicleModified", 
    "isDifferentWithInitialBasketVeh", 
    "isTopModulesSelected", 
    "itemsCache", 
    "removeBattleBooster", 
    "removeEquipment", 
    "removeOptionalDevice", 
    "removePostProgression", 
    "resetCrewSkills", 
    "resetToDefault", 
    "selectCamouflage", 
    "selectCrewSkills", 
    "selectShell", 
    "selectTopModules", 
    "setModules", 
    "swapEquipment", 
    "swapOptionalDevice", 
    "uiLoader"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareConfiguratorMainMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__canClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 814, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__checkAndRemoveIncompatibleEquipments

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 936, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__getStockModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__getTopModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__installBattleBooster

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__installEquipment

- Kind: method
- Signature: (self, intCD, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "slotIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 885, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__installPostProgression

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__isHasDifferences

- Kind: method
- Signature: (self, strCD, equipment, basketVehCrewLvl, basketVehCrewSkills, selShellIndex, hasCamouflage, battleBooster, dynSlotType, postProgressionState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "strCD", 
      "equipment", 
      "basketVehCrewLvl", 
      "basketVehCrewSkills", 
      "selShellIndex", 
      "hasCamouflage", 
      "battleBooster", 
      "dynSlotType", 
      "postProgressionState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__launchOptDeviceRemoving

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__notifyViews

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__onBasketParametersChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__onBasketStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__recalculateCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__updateSelectedShell

- Kind: method
- Signature: (self, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 807, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.applyNewParameters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.as_showViewS

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.changeDynRoleSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.closeView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forcedBackAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getBasketVehCmpData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCrewSkillsManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 482, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentCrewSkillLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentShellIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentVehicleCopy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getInitialVehicleData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 502, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.installBattleBooster

- Kind: method
- Signature: (self, newId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.installEquipment

- Kind: method
- Signature: (self, newId, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newId", 
      "slotIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.installOptionalDevice

- Kind: method
- Signature: (self, newId, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newId", 
      "slotIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.installPostProgression

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.isCamouflageSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.isCurrentVehicleModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.isDifferentWithInitialBasketVeh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.isTopModulesSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.removeBattleBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.removeEquipment

- Kind: method
- Signature: (self, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.removeOptionalDevice

- Kind: method
- Signature: (self, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.removePostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 729, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.resetCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.resetToDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.selectCamouflage

- Kind: method
- Signature: (self, select)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "select"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.selectCrewSkills

- Kind: method
- Signature: (self, skills)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skills"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.selectShell

- Kind: method
- Signature: (self, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.selectTopModules

- Kind: method
- Signature: (self, select)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "select"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.setModules

- Kind: method
- Signature: (self, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modules"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.swapEquipment

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.swapOptionalDevice

- Kind: method
- Signature: (self, leftID, rightID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftID", 
      "rightID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMainMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "as_showViewS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleCompareCommonViewMeta.VehicleCompareCommonViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMainMeta.as_showViewS

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMainMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareConfiguratorMainMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_VehicleCompareConfiguratorView__isChoiceOfModulesAvailable", 
    "_VehicleCompareConfiguratorView__updateControlBtns", 
    "_VehicleCompareConfiguratorView__updateParametersView", 
    "_VehicleCompareConfiguratorView__updateShellSlots", 
    "_VehicleCompareConfiguratorView__updateSkillsData", 
    "_VehicleCompareConfiguratorView__updateSlotsData", 
    "_dispose", 
    "_init", 
    "_onRegisterFlashComponent", 
    "applyConfig", 
    "installDevice", 
    "itemsCache", 
    "onBasketParametersChanged", 
    "onBattleBoosterUpdated", 
    "onCamouflageUpdated", 
    "onChangeDynSlot", 
    "onCloseView", 
    "onCrewLevelUpdated", 
    "onCrewSkillUpdated", 
    "onEquipmentUpdated", 
    "onModulesUpdated", 
    "onOptDeviceUpdated", 
    "onPostProgressionUpdated", 
    "onResetToDefault", 
    "onShellsUpdated", 
    "removeDevice", 
    "resetConfig", 
    "showModules", 
    "toggleTopModules"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorViewMeta.VehicleCompareConfiguratorViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__isChoiceOfModulesAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__updateControlBtns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__updateParametersView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__updateShellSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__updateSkillsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__updateSlotsData

- Kind: method
- Signature: (self, slotsTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotsTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.applyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.installDevice

- Kind: method
- Signature: (self, newId, slotType, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "newId", 
      "slotType", 
      "slotIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onBasketParametersChanged

- Kind: method
- Signature: (self, basketVehData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "basketVehData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onBattleBoosterUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onCamouflageUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onChangeDynSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onCloseView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onCrewLevelUpdated

- Kind: method
- Signature: (self, newLvl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newLvl"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onCrewSkillUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onEquipmentUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onModulesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onOptDeviceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onPostProgressionUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onResetToDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onShellsUpdated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updateShells", 
      "selectedIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "-1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.removeDevice

- Kind: method
- Signature: (self, slotType, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "slotIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.resetConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.showModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.toggleTopModules

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "as_disableCamoS", 
    "as_setAmmoS", 
    "as_setCamoS", 
    "as_setDevicesDataS", 
    "as_setIsPostProgressionEnabledS", 
    "as_setSelectedAmmoIndexS", 
    "as_setTopModulesSelectedS", 
    "camoSelected", 
    "removeDevice", 
    "selectShell", 
    "showModules", 
    "toggleTopModules"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_base.VehicleCompareConfiguratorBaseView"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_disableCamoS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareConfiguratorViewMeta.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setAmmoS

- Kind: method
- Signature: (self, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shells"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareConfiguratorViewMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setCamoS

- Kind: method
- Signature: (self, selected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selected"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareConfiguratorViewMeta.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setDevicesDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareConfiguratorViewMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setIsPostProgressionEnabledS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareConfiguratorViewMeta.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setSelectedAmmoIndexS

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareConfiguratorViewMeta.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setTopModulesSelectedS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareConfiguratorViewMeta.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.camoSelected

- Kind: method
- Signature: (self, selected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "selected"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareConfiguratorViewMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.removeDevice

- Kind: method
- Signature: (self, slotType, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "slotIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareConfiguratorViewMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.selectShell

- Kind: method
- Signature: (self, shellId, slotIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shellId", 
      "slotIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareConfiguratorViewMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.showModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareConfiguratorViewMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.toggleTopModules

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleCompareConfiguratorViewMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createDataProvider", 
    "_dispose", 
    "_getVehicleCache", 
    "getVehicle", 
    "init"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters._createDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_parameters.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_parameters.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters._getVehicleCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_parameters.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_parameters.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "initialVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_parameters.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultFeaturesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultPairsState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultUnlocksState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.addDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.addFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.addUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.clean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "removeUnlocks", 
      "removePairs", 
      "removeFeatures", 
      "removeDisabledSwitches"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.disabledSwitches

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.features

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.getDefaultState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.getPair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.hasFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isResearchedTree

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isSwitchDisabled

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isUnlocked

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.pairs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removeDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removeFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removePair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removeUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.setPair

- Kind: method
- Signature: (self, stepID, pairTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stepID", 
      "pairTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toActionCDs

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toBattleActionCDsPack

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toRawData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toggleSwitchLayout

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.unlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._CmpOptDeviceRemover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getMsgCtx", 
    "_request"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleProcessor"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._CmpOptDeviceRemover._getMsgCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._CmpOptDeviceRemover", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._CmpOptDeviceRemover._request

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._CmpOptDeviceRemover", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._ConfigFittingSlotVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.fitting_slot_vo.FittingSlotVO"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._EMPTY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._getSlotDataIndexes

- Kind: function
- Signature: (slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._getVehicleModulesBySlotType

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_compare/cmp_configurator_view.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/i18n.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.adisp_process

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "memo", 
      "_nil"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.getFittingSlotsData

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.iteritems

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
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.itervalues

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.pushMessagesFromResult

- Kind: function
- Signature: (resultMsg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "resultMsg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/SystemMessages.py", 
    "first_line": 152, 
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

- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CompareInteractingItem — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CompareInteractingItem.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CompareInteractingItem — INHERITS → gui.impl.lobby.tank_setup.interactors.base.InteractingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager._applyTankmanSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.changeCrewSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.getCrewSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.getSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.recalculateCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager.updateSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewSkillsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.CrewTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.FittingSlotVO — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.FittingSlotVO._prepareModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.FittingSlotVO — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.formatters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.scale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.tutorial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LoadViewEvent — INHERITS → gui.shared.events._ViewEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LobbySubView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.LobbySubView — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor._formMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor._getMsgCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.ModuleProcessor — INHERITS → gui.shared.gui_items.processors.ItemProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.SFViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEHICLE_COMPARE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEH_COMPARE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEH_COMPARE.cartpopover_configurationtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VEH_COMPARE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView._VehicleCompareConfiguratorBaseView__tryToInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView._init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onBasketParametersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onBattleBoosterUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onCamouflageUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onCrewLevelUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onCrewSkillUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onEquipmentUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onModulesUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onOptDeviceUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onPostProgressionUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onResetToDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onShellsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.onShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView.setContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorBaseView — INHERITS → gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorBaseViewMeta.VehicleCompareConfiguratorBaseViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMainMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMainMeta.as_showViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMainMeta — INHERITS → gui.Scaleform.daapi.view.meta.VehicleCompareCommonViewMeta.VehicleCompareCommonViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__canClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__checkAndRemoveIncompatibleEquipments (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__getStockModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__getTopModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__installBattleBooster (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__installEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__isHasDifferences (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__launchOptDeviceRemoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__notifyViews (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__onBasketParametersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__onBasketStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__recalculateCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._VehicleCompareConfiguratorMain__updateSelectedShell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.as_showViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.changeDynRoleSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getBasketVehCmpData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCrewSkillsManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentCrewSkillLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentShellIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentVehicleCopy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getCurrentVehicleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.getInitialVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.installBattleBooster (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.installEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.installOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.isCamouflageSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.isCurrentVehicleModified (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.isDifferentWithInitialBasketVeh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.isTopModulesSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.removeBattleBooster (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.removeEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.removeOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.removePostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.resetCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.resetToDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.selectCamouflage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.selectCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.selectShell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.selectTopModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.setModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.swapEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain.swapOptionalDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — INHERITS → gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorMain — INHERITS → gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorMainMeta.VehicleCompareConfiguratorMainMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_disableCamoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setAmmoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setCamoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setDevicesDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setIsPostProgressionEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setSelectedAmmoIndexS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.as_setTopModulesSelectedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.camoSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.removeDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.selectShell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.showModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta.toggleTopModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_base.VehicleCompareConfiguratorBaseView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__isChoiceOfModulesAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__updateControlBtns (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__updateParametersView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__updateShellSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__updateSkillsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._VehicleCompareConfiguratorView__updateSlotsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.applyConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.installDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onBasketParametersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onBattleBoosterUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onCamouflageUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onChangeDynSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onCloseView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onCrewLevelUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onCrewSkillUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onEquipmentUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onModulesUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onOptDeviceUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onPostProgressionUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onResetToDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.onShellsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.removeDevice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.resetConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.showModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView.toggleTopModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareConfiguratorView — INHERITS → gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorViewMeta.VehicleCompareConfiguratorViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters._createDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters._getVehicleCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters.getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleCompareParameters — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.VehicleParameters.VehicleParameters (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.addFeature (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.addUnlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.clean (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.getDefaultState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.getPair (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.hasFeature (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removeFeature (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removePair (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.removeUnlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.setPair (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toActionCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toRawData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.features (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.pairs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState.unlocks (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.VehicleState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._CmpOptDeviceRemover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._CmpOptDeviceRemover._getMsgCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._CmpOptDeviceRemover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._CmpOptDeviceRemover._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._CmpOptDeviceRemover — INHERITS → gui.shared.gui_items.processors.module.ModuleProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view._ConfigFittingSlotVO — INHERITS → gui.Scaleform.daapi.view.lobby.shared.fitting_slot_vo.FittingSlotVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view — IMPORTS → gui.shared.gui_items.vehicle_adjusters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:36:21Z | runtime_introspection | Read-only REPL inventory: 526 symbols and 517 relationships.
