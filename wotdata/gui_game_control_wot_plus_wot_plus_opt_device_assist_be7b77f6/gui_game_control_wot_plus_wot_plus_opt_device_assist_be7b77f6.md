# gui.game_control.wot_plus.wot_plus_opt_device_assist runtime API

- Module: gui.game_control.wot_plus.wot_plus_opt_device_assist
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:04Z
- Symbols: 222
- Resources: 0

## Runtime symbols

### gui.game_control.wot_plus.wot_plus_opt_device_assist

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "EquipmentForSubscribersCache", 
    "GENERIC_OPTIONAL_DEVICE_MAP_TO_EQUIPMENT_NAME", 
    "GUI_ITEM_TYPE", 
    "GenericOptionalDevice", 
    "IItemsCache", 
    "ILobbyContext", 
    "IPlatoonController", 
    "IWotPlusController", 
    "OPTIONAL_DEVICES_USAGE_CONFIG", 
    "OptDeviceAssistType", 
    "OptionalDevicesAssistantCtrl", 
    "OptionalDevicesUsageConst", 
    "PREBATTLE_TYPE", 
    "REQ_CRITERIA", 
    "SharedEvent", 
    "SupportedWTRRange", 
    "SupportedWotldaLoadoutType", 
    "VehicleLevelClassRoleGroup", 
    "VehicleLoadout", 
    "_IOptDeviceAssistDataProvider", 
    "_OptDevicesAssistLocalDataProvider", 
    "_RemoteDataProvider", 
    "_USAGE_CONFIG_FILE", 
    "_USAGE_CONFIG_FILE_LEGENDARY", 
    "_logger", 
    "_sortComparator", 
    "_sortDevices", 
    "absolute_import", 
    "convertServerDiffToRichTypes", 
    "dependency", 
    "g_eventBus", 
    "logging", 
    "partial", 
    "prbEntityProperty", 
    "readOptionalDevicesUsageConfig", 
    "readOptionalDevicesUsageFallbackConfig", 
    "typing", 
    "vehicleOptDeviceLoadoutsSchema"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.EVENT_BUS_SCOPE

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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.EquipmentForSubscribersCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CACHE_TYPE", 
    "getLoadout"
  ], 
  "bases": [
    "gui.game_control.wotlda.cache.WotldaCache"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.EquipmentForSubscribersCache.getLoadout

- Kind: method
- Signature: (self, vehicleID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.EquipmentForSubscribersCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/cache.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.GUI_ITEM_TYPE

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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.GenericOptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "ADDIT_INVISIBILITY_DEVICE", 
    "AIMING_STABILIZER", 
    "ANTIFRAGMENTATION_LINING", 
    "CAMOUFLAGE_NET", 
    "COATED_OPTICS", 
    "COMMANDERS_VIEW", 
    "ENHANCED_AIM_DRIVES", 
    "GROUSERS", 
    "HEALTH_RESERVE", 
    "IMPROVED_CONFIGURATION", 
    "IMPROVED_SIGHTS", 
    "MODERNIZED_AIM_DRIVES_AIMING_STABILIZER", 
    "MODERNIZED_EXTRA_HEALTH_RESERVE_ANTIFRAGMENTATION_LINING", 
    "MODERNIZED_IMPROVED_SIGHTS_ENHANCED_AIM_DRIVES", 
    "MODERNIZED_TURBOCHARGER_ROTATION_MECHANISM", 
    "RADIO_COMMUNICATION", 
    "RAMMER", 
    "ROTATION_MECHANISM", 
    "STEREOSCOPE", 
    "TURBOCHARGER", 
    "VENTILATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache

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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.buildExtendedSquadInfoVo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.canSelectSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.canStartSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.cancelSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.createPlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startAutoSearchOnUnitJoin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.destroyUI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hideOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.evaluateVisibility

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toggleUI"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getAllowedTankLevels

- Kind: method
- Signature: (self, prebattleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattleType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getChannelController

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getCurrentSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getExpandedSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getFunctionalState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPermissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 766, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPlatoonSlotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPlayerInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPopoverParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPrbEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPrbEntityType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getSquadManStates

- Kind: method
- Signature: (self, player, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getUserSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasFreeSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasSearchSupport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasSelectorPopover

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasVehiclesForSearch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tierLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasWelcomeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isAnyPlatoonUIShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInCoolDown

- Kind: method
- Signature: (self, requestType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInPlatoon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isPlayerRoleAutoSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isSearchingForPlayersEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isTankLevelPreferenceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isUnitWithPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isVOIPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.leavePlatoon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isExit", 
      "ignoreConfirmation", 
      "parent"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Kind: method
- Signature: (self, slots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slots"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.processPlatoonActions

- Kind: method
- Signature: (self, mapID, entity, currentVehicle, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "mapID", 
      "entity", 
      "currentVehicle", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 788, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.registerPlatoonTank

- Kind: method
- Signature: (self, platoonTank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "platoonTank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.requestPlayerQueueInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.resetUnitTierFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.saveUserSearchFlags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.setPlatoonPopoverPosition

- Kind: method
- Signature: (self, xPopoverOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xPopoverOffset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.setPopoverParams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 794, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.startSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 760, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.togglePlayerReadyAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skipAmmocheck", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OPTIONAL_DEVICES_USAGE_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptDeviceAssistType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMBINED", 
    "LINKED", 
    "NODATA", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "OPT_DEVICE_ASSIST_DATA_CHANGED", 
    "_OptionalDevicesAssistantCtrl__isDataRetrievingAllowed", 
    "_OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged", 
    "_PREBATTLE_TYPES_TO_LOADOUT_TYPE", 
    "_SUPPORTED_PREBATTLE_TYPES", 
    "_platoonCtrl", 
    "_sortOptDevicesPresets", 
    "_wotPlusCtrl", 
    "addSupportedBattleType", 
    "deleteClientCacheFile", 
    "destroy", 
    "fillRemotePresets", 
    "getMostPopularLoadout", 
    "getPopularOptDevicesPresets", 
    "heatCache", 
    "prbEntity", 
    "remoteClientCacheUpdatedAt", 
    "start", 
    "stop", 
    "vehicleHasLoadout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__isDataRetrievingAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl._sortOptDevicesPresets

- Kind: method
- Signature: (self, vehicle, common, legendary)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "common", 
      "legendary"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.addSupportedBattleType

- Kind: method
- Signature: (cls, battleType, loadoutType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "battleType", 
      "loadoutType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.deleteClientCacheFile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.fillRemotePresets

- Kind: method
- Signature: (self, presets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "presets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.getMostPopularLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.getPopularOptDevicesPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.heatCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.remoteClientCacheUpdatedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.vehicleHasLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesUsageConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COPY", 
    "REMOVE", 
    "UPDATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA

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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.SharedEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GOLD", 
    "LEGEND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "allRanges"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange.allRanges

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/constants.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWotldaLoadoutType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREW", 
    "EASY_TANK_EQUIP", 
    "ONSLAUGHT", 
    "RANDOM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleLevelClassRoleGroup(level, vehClass, role)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "level", 
    "role", 
    "vehClass"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleLevelClassRoleGroup object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleLevelClassRoleGroup object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup.vehClass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleLoadout(devices, percentage)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "devices", 
    "percentage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleLoadout object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleLoadout object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout", 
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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout.devices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout.percentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getPresets", 
    "hasLoadout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider.getPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider.hasLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_checkOptionalDevicesCompatibilityWithVehicle", 
    "_getOptionalDevicesFromCache", 
    "_getOptionalDevicesFromCacheLegendary", 
    "_itemsCache", 
    "_lobbyContext", 
    "_onServerSettingsChange", 
    "_searchVehicleLoadoutsInCache", 
    "_searchVehicleLoadoutsInCacheLegendary", 
    "_syncServerSettings", 
    "_wotPlusController", 
    "destroy", 
    "getMostPopularLoadout", 
    "getPresets", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._checkOptionalDevicesCompatibilityWithVehicle

- Kind: method
- Signature: (self, vehicleLoadouts, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleLoadouts", 
      "vehicle"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._getOptionalDevicesFromCache

- Kind: method
- Signature: (self, vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._getOptionalDevicesFromCacheLegendary

- Kind: method
- Signature: (self, vehCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehCompDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._onServerSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._searchVehicleLoadoutsInCache

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._searchVehicleLoadoutsInCacheLegendary

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._syncServerSettings

- Kind: method
- Signature: (self, serverDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.getMostPopularLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.getPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_generateEmptyPreset", 
    "_getRawPreset", 
    "_onCacheRead", 
    "clientCacheUpdatedAt", 
    "deleteCacheFile", 
    "destroy", 
    "fillPresets", 
    "getPresetByLoadoutType", 
    "initiated", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider._generateEmptyPreset

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider._getRawPreset

- Kind: method
- Signature: (self, loadoutType, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "loadoutType", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider._onCacheRead

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.clientCacheUpdatedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.deleteCacheFile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.fillPresets

- Kind: method
- Signature: (self, loadouts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadouts"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.getPresetByLoadoutType

- Kind: method
- Signature: (self, loadoutType, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "loadoutType", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.initiated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withDelete"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._USAGE_CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._USAGE_CONFIG_FILE_LEGENDARY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._logger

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

### gui.game_control.wot_plus.wot_plus_opt_device_assist._sortComparator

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

### gui.game_control.wot_plus.wot_plus_opt_device_assist._sortDevices

- Kind: function
- Signature: (vehicle, loadout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "loadout"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.convertServerDiffToRichTypes

- Kind: function
- Signature: (configDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "configDict"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/optional_devices_usage_config.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.readOptionalDevicesUsageConfig

- Kind: function
- Signature: (fileName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fileName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/optional_devices_assistant_config.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.readOptionalDevicesUsageFallbackConfig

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
    "filename": "scripts/client/account_helpers/optional_devices_assistant_config.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.vehicleOptDeviceLoadoutsSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsSchema"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.wot_plus.wot_plus_opt_device_assist.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.EquipmentForSubscribersCache — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.EquipmentForSubscribersCache.getLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.EquipmentForSubscribersCache — INHERITS → gui.game_control.wotlda.cache.WotldaCache (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.GenericOptionalDevice — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.init (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.update (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.items (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.startSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getState (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getTier (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptDeviceAssistType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__isDataRetrievingAllowed (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl._sortOptDevicesPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.addSupportedBattleType (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.deleteClientCacheFile (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.fillRemotePresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.getMostPopularLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.getPopularOptDevicesPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.heatCache (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.start (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.stop (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.vehicleHasLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.prbEntity (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.remoteClientCacheUpdatedAt (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesUsageConst — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.SharedEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange.allRanges (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWotldaLoadoutType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup._asdict (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup._make (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup._replace (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup.level (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup.role (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup.vehClass (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout._asdict (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout._make (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout._replace (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout.devices (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout.percentage (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider.getPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider.hasLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._checkOptionalDevicesCompatibilityWithVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._getOptionalDevicesFromCache (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._getOptionalDevicesFromCacheLegendary (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._onServerSettingsChange (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._searchVehicleLoadoutsInCache (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._searchVehicleLoadoutsInCacheLegendary (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._syncServerSettings (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.getMostPopularLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.getPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.start (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.stop (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider — INHERITS → gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider._generateEmptyPreset (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider._getRawPreset (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider._onCacheRead (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.deleteCacheFile (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.fillPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.getPresetByLoadoutType (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.start (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider — DECLARES_METHOD → gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.stop (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.clientCacheUpdatedAt (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider — DECLARES_PROPERTY → gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.initiated (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider — INHERITS → gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wot_plus.wot_plus_opt_device_assist — EXPOSES_RUNTIME_INSTANCE → gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsSchema (Instance found in module global namespace)
- gui.game_control.wot_plus.wot_plus_opt_device_assist — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.wot_plus.wot_plus_opt_device_assist — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.wot_plus.wot_plus_opt_device_assist — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:04Z | runtime_introspection | Read-only REPL inventory: 222 symbols and 215 relationships.
